package fraymus.boundary;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.security.*;
import java.security.spec.X509EncodedKeySpec;
import java.time.Duration;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

import fraymus.emotion.EmotionJson;

/**
 * RealmBoundaryEngine — Enforces strict cryptographic boundary separation between
 * FRAYMUS_STUDIO and FRAYMUS_AGENCY. Validates signed handoffs, anti-replay nonces,
 * and scoped directory sandboxing.
 */
public class RealmBoundaryEngine {
    public static final String REALM_STUDIO = "FRAYMUS_STUDIO";
    public static final String REALM_AGENCY = "FRAYMUS_AGENCY";

    private final Path root;
    private final Path studioRoot;
    private final Path agencyRoot;

    // Trusted Public Keys mapped to Realm
    private final Map<String, String> trustedRealmKeys = new ConcurrentHashMap<>();
    // Seen Nonces to prevent replay attacks
    private final Set<String> seenNonces = Collections.newSetFromMap(new ConcurrentHashMap<>());

    public RealmBoundaryEngine(Path root) {
        this.root = root.toAbsolutePath().normalize();
        this.studioRoot = this.root.resolve("data").resolve("studio");
        this.agencyRoot = this.root.resolve("data").resolve("agency");
        initDirs();
    }

    private void initDirs() {
        try {
            Files.createDirectories(studioRoot);
            Files.createDirectories(agencyRoot);
        } catch (IOException e) {
            System.err.println("RealmBoundaryEngine init error: " + e.getMessage());
        }
    }

    public void registerTrustedKey(String realm, String publicKeyHex) {
        if (publicKeyHex != null && realm != null) {
            trustedRealmKeys.put(publicKeyHex.toLowerCase(Locale.ROOT), realm.toUpperCase(Locale.ROOT));
        }
    }

    public boolean isTrustedKeyForRealm(String realm, String publicKeyHex) {
        if (realm == null || publicKeyHex == null) return false;
        String assignedRealm = trustedRealmKeys.get(publicKeyHex.toLowerCase(Locale.ROOT));
        return realm.equalsIgnoreCase(assignedRealm);
    }

    public static String computeHandoffCanonical(String src, String tgt, String action, String payloadHash, String nonce, String timestamp) {
        return (src != null ? src : "") + "|"
                + (tgt != null ? tgt : "") + "|"
                + (action != null ? action : "") + "|"
                + (payloadHash != null ? payloadHash : "") + "|"
                + (nonce != null ? nonce : "") + "|"
                + (timestamp != null ? timestamp : "");
    }

    public boolean verifySignature(String canonical, String sigHex, String pubHex) {
        try {
            byte[] pubBytes = HexFormat.of().parseHex(pubHex);
            byte[] sigBytes = HexFormat.of().parseHex(sigHex);
            KeyFactory kf = KeyFactory.getInstance("Ed25519");
            PublicKey pub = kf.generatePublic(new X509EncodedKeySpec(pubBytes));
            Signature ver = Signature.getInstance("Ed25519");
            ver.initVerify(pub);
            ver.update(canonical.getBytes(StandardCharsets.UTF_8));
            return ver.verify(sigBytes);
        } catch (Exception e) {
            return false;
        }
    }

    public BoundaryResult validateAndExecuteHandoff(Map<String, Object> handoff) {
        String src = String.valueOf(handoff.getOrDefault("source_realm", ""));
        String tgt = String.valueOf(handoff.getOrDefault("target_realm", ""));
        String action = String.valueOf(handoff.getOrDefault("action", ""));
        String payload = String.valueOf(handoff.getOrDefault("payload", ""));
        String nonce = String.valueOf(handoff.getOrDefault("nonce", ""));
        String ts = String.valueOf(handoff.getOrDefault("timestamp", ""));
        String sig = String.valueOf(handoff.getOrDefault("signature", ""));
        String pub = String.valueOf(handoff.getOrDefault("public_key", ""));

        // 1. Check required fields
        if (src.isBlank() || tgt.isBlank() || action.isBlank() || nonce.isBlank() || ts.isBlank() || sig.isBlank() || pub.isBlank()) {
            return new BoundaryResult(false, 400, "MISSING_REQUIRED_FIELDS", "Signed handoff envelope missing required fields");
        }

        // 2. Anti-replay check
        if (seenNonces.contains(nonce)) {
            return new BoundaryResult(false, 403, "REPLAY_ATTACK_DETECTED", "Handoff nonce has already been consumed: " + nonce);
        }

        // 3. Freshness check (within 10 minutes)
        try {
            Instant t = Instant.parse(ts);
            long diffSec = Math.abs(Duration.between(t, Instant.now()).getSeconds());
            if (diffSec > 600) {
                return new BoundaryResult(false, 403, "TIMESTAMP_EXPIRED", "Handoff timestamp is expired (> 10m clock drift)");
            }
        } catch (Exception e) {
            return new BoundaryResult(false, 400, "INVALID_TIMESTAMP", "Malformed ISO timestamp: " + ts);
        }

        // 4. Verify cryptographic signature
        MessageDigest md;
        try {
            md = MessageDigest.getInstance("SHA-256");
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
        String payloadHash = "sha256:" + HexFormat.of().formatHex(md.digest(payload.getBytes(StandardCharsets.UTF_8)));
        String canonical = computeHandoffCanonical(src, tgt, action, payloadHash, nonce, ts);

        if (!verifySignature(canonical, sig, pub)) {
            return new BoundaryResult(false, 403, "SIGNATURE_INVALID", "Ed25519 signature verification failed over canonical handoff payload");
        }

        // 5. Verify source realm authorization
        if (!trustedRealmKeys.isEmpty() && !isTrustedKeyForRealm(src, pub)) {
            return new BoundaryResult(false, 403, "UNAUTHORIZED_REALM_SIGNER", "Public key is not authorized for source realm: " + src);
        }

        // Mark nonce as consumed
        seenNonces.add(nonce);
        return new BoundaryResult(true, 200, "AUTHORIZED", "Signed handoff between " + src + " and " + tgt + " approved");
    }

    public BoundaryResult writeScopedFile(String realm, String relativePath, String content) {
        Path allowedRoot;
        if (REALM_STUDIO.equalsIgnoreCase(realm)) {
            allowedRoot = studioRoot;
        } else if (REALM_AGENCY.equalsIgnoreCase(realm)) {
            allowedRoot = agencyRoot;
        } else {
            return new BoundaryResult(false, 403, "UNKNOWN_REALM", "Write rejected: unrecognized realm " + realm);
        }

        try {
            Path target = allowedRoot.resolve(relativePath).toAbsolutePath().normalize();
            if (!target.startsWith(allowedRoot)) {
                return new BoundaryResult(false, 403, "PATH_TRAVERSAL_DETECTED", "Write rejected: target path escapes realm root sandbox");
            }
            Files.createDirectories(target.getParent());
            Files.writeString(target, content != null ? content : "", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING);
            return new BoundaryResult(true, 200, "FILE_WRITTEN", "File safely written to " + target.toString());
        } catch (Exception e) {
            return new BoundaryResult(false, 500, "WRITE_FAILED", "Filesystem error: " + e.getMessage());
        }
    }

    public static class BoundaryResult {
        public final boolean allowed;
        public final int statusCode;
        public final String code;
        public final String message;

        public BoundaryResult(boolean allowed, int statusCode, String code, String message) {
            this.allowed = allowed;
            this.statusCode = statusCode;
            this.code = code;
            this.message = message;
        }

        public Map<String, Object> toMap() {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("allowed", allowed);
            m.put("statusCode", statusCode);
            m.put("code", code);
            m.put("message", message);
            return m;
        }
    }
}
