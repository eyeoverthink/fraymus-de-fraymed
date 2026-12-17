package fraymus.crypto;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;
import java.security.*;
import java.security.spec.PKCS8EncodedKeySpec;
import java.security.spec.X509EncodedKeySpec;
import java.time.Instant;
import java.util.*;

import fraymus.emotion.EmotionJson;

/**
 * CryptoEngine — Standard SHA-256, Ed25519 signing/verification, and append-only hash-chained receipts.
 */
public class CryptoEngine {
    private final Path root;
    private final Path receiptLedgerPath;
    private KeyPair residentKeyPair;
    private String residentPubKeyHex;
    private String lastReceiptHash = "sha256:0000000000000000000000000000000000000000000000000000000000000000";
    private final List<Map<String, Object>> receipts = new ArrayList<>();

    public CryptoEngine(Path root) {
        this.root = root;
        this.receiptLedgerPath = root.resolve("data").resolve("receipts").resolve("receipts.jsonl");
        initKeys();
        initLedger();
    }

    private void initKeys() {
        try {
            Path keyDir = root.resolve("data").resolve("keys");
            Files.createDirectories(keyDir);
            Path privPath = keyDir.resolve("resident_ed25519.priv");
            Path pubPath = keyDir.resolve("resident_ed25519.pub");

            if (Files.exists(privPath) && Files.exists(pubPath)) {
                byte[] privBytes = HexFormat.of().parseHex(Files.readString(privPath).trim());
                byte[] pubBytes = HexFormat.of().parseHex(Files.readString(pubPath).trim());
                KeyFactory kf = KeyFactory.getInstance("Ed25519");
                PrivateKey priv = kf.generatePrivate(new PKCS8EncodedKeySpec(privBytes));
                PublicKey pub = kf.generatePublic(new X509EncodedKeySpec(pubBytes));
                this.residentKeyPair = new KeyPair(pub, priv);
                this.residentPubKeyHex = HexFormat.of().formatHex(pub.getEncoded());
            } else {
                KeyPairGenerator kpg = KeyPairGenerator.getInstance("Ed25519");
                this.residentKeyPair = kpg.generateKeyPair();
                byte[] privEncoded = this.residentKeyPair.getPrivate().getEncoded();
                byte[] pubEncoded = this.residentKeyPair.getPublic().getEncoded();
                this.residentPubKeyHex = HexFormat.of().formatHex(pubEncoded);
                Files.writeString(privPath, HexFormat.of().formatHex(privEncoded));
                Files.writeString(pubPath, this.residentPubKeyHex);
            }
        } catch (Exception e) {
            try {
                KeyPairGenerator kpg = KeyPairGenerator.getInstance("Ed25519");
                this.residentKeyPair = kpg.generateKeyPair();
                this.residentPubKeyHex = HexFormat.of().formatHex(this.residentKeyPair.getPublic().getEncoded());
            } catch (Exception ex) {
                throw new RuntimeException("Failed to initialize Ed25519 keys", ex);
            }
        }
    }

    private void initLedger() {
        try {
            if (Files.exists(receiptLedgerPath)) {
                List<String> lines = Files.readAllLines(receiptLedgerPath, StandardCharsets.UTF_8);
                for (String line : lines) {
                    String trimmed = line.trim();
                    if (trimmed.isEmpty()) continue;
                    Object parsed = EmotionJson.parse(trimmed);
                    if (parsed instanceof Map<?, ?> m) {
                        Map<String, Object> cast = new LinkedHashMap<>();
                        for (Map.Entry<?, ?> e : m.entrySet()) {
                            cast.put(e.getKey().toString(), e.getValue());
                        }
                        receipts.add(cast);
                        lastReceiptHash = computeReceiptHash(cast);
                    }
                }
            } else {
                Files.createDirectories(receiptLedgerPath.getParent());
                Files.createFile(receiptLedgerPath);
            }
        } catch (Exception e) {
            System.err.println("Failed to read receipt ledger: " + e.getMessage());
        }
    }

    public static String sha256Hex(String text) {
        if (text == null) text = "";
        return sha256Hex(text.getBytes(StandardCharsets.UTF_8));
    }

    public static String sha256Hex(byte[] bytes) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] digest = md.digest(bytes);
            return "sha256:" + HexFormat.of().formatHex(digest);
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException(e);
        }
    }

    public String computeCanonicalPayload(String id, String corrId, String actor, String action, String inHash, String outHash, String ts, String prevHash) {
        return (id != null ? id : "") + "|"
                + (corrId != null ? corrId : "") + "|"
                + (actor != null ? actor : "") + "|"
                + (action != null ? action : "") + "|"
                + (inHash != null ? inHash : "") + "|"
                + (outHash != null ? outHash : "") + "|"
                + (ts != null ? ts : "") + "|"
                + (prevHash != null ? prevHash : "");
    }

    public String computeReceiptHash(Map<String, Object> r) {
        String id = String.valueOf(r.getOrDefault("id", ""));
        String corrId = String.valueOf(r.getOrDefault("correlation_id", ""));
        String actor = String.valueOf(r.getOrDefault("actor", ""));
        String action = String.valueOf(r.getOrDefault("action", ""));
        String inHash = String.valueOf(r.getOrDefault("input_hash", ""));
        String outHash = String.valueOf(r.getOrDefault("output_hash", ""));
        String ts = String.valueOf(r.getOrDefault("timestamp", ""));
        String prevHash = String.valueOf(r.getOrDefault("prev_receipt_hash", ""));
        String sig = String.valueOf(r.getOrDefault("signature", ""));

        String payload = computeCanonicalPayload(id, corrId, actor, action, inHash, outHash, ts, prevHash) + "|" + sig;
        return sha256Hex(payload);
    }

    public synchronized Map<String, Object> createReceipt(String correlationId, String actor, String action, String inputPayload, String outputPayload) {
        String inHash = sha256Hex(inputPayload);
        String outHash = sha256Hex(outputPayload);
        String ts = Instant.now().toString();
        String id = "rcpt-" + System.currentTimeMillis() + "-" + sha256Hex(ts + action).substring(7, 15);
        String prevHash = this.lastReceiptHash;

        String canonical = computeCanonicalPayload(id, correlationId, actor, action, inHash, outHash, ts, prevHash);
        byte[] sigBytes;
        try {
            Signature sig = Signature.getInstance("Ed25519");
            sig.initSign(residentKeyPair.getPrivate());
            sig.update(canonical.getBytes(StandardCharsets.UTF_8));
            sigBytes = sig.sign();
        } catch (Exception e) {
            throw new RuntimeException("Ed25519 sign error: " + e.getMessage(), e);
        }
        String sigHex = HexFormat.of().formatHex(sigBytes);

        Map<String, Object> receipt = new LinkedHashMap<>();
        receipt.put("id", id);
        receipt.put("correlation_id", correlationId != null ? correlationId : UUID.randomUUID().toString());
        receipt.put("actor", actor);
        receipt.put("action", action);
        receipt.put("input_hash", inHash);
        receipt.put("output_hash", outHash);
        receipt.put("timestamp", ts);
        receipt.put("prev_receipt_hash", prevHash);
        receipt.put("signature", sigHex);
        receipt.put("public_key", residentPubKeyHex);

        String receiptHash = computeReceiptHash(receipt);
        receipt.put("receipt_hash", receiptHash);

        this.lastReceiptHash = receiptHash;
        this.receipts.add(receipt);

        try {
            Files.writeString(receiptLedgerPath, EmotionJson.toJson(receipt) + "\n", StandardCharsets.UTF_8, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            throw new RuntimeException("Durable receipt append failed: " + e.getMessage(), e);
        }

        return receipt;
    }

    public boolean verifyReceipt(Map<String, Object> r) {
        return verifyReceipt(r, null);
    }

    public boolean verifyReceipt(Map<String, Object> r, Set<String> trustedPublicKeys) {
        try {
            String id = String.valueOf(r.getOrDefault("id", ""));
            String corrId = String.valueOf(r.getOrDefault("correlation_id", ""));
            String actor = String.valueOf(r.getOrDefault("actor", ""));
            String action = String.valueOf(r.getOrDefault("action", ""));
            String inHash = String.valueOf(r.getOrDefault("input_hash", ""));
            String outHash = String.valueOf(r.getOrDefault("output_hash", ""));
            String ts = String.valueOf(r.getOrDefault("timestamp", ""));
            String prevHash = String.valueOf(r.getOrDefault("prev_receipt_hash", ""));
            String sigHex = String.valueOf(r.getOrDefault("signature", ""));
            String pubHex = String.valueOf(r.getOrDefault("public_key", ""));

            if (sigHex.isEmpty() || pubHex.isEmpty()) return false;
            if (trustedPublicKeys != null && !trustedPublicKeys.isEmpty() && !trustedPublicKeys.contains(pubHex.toLowerCase(Locale.ROOT))) {
                return false;
            }

            byte[] pubBytes = HexFormat.of().parseHex(pubHex);
            byte[] sigBytes = HexFormat.of().parseHex(sigHex);

            KeyFactory kf = KeyFactory.getInstance("Ed25519");
            PublicKey pub = kf.generatePublic(new X509EncodedKeySpec(pubBytes));

            Signature ver = Signature.getInstance("Ed25519");
            ver.initVerify(pub);
            String canonical = computeCanonicalPayload(id, corrId, actor, action, inHash, outHash, ts, prevHash);
            ver.update(canonical.getBytes(StandardCharsets.UTF_8));
            return ver.verify(sigBytes);
        } catch (Exception e) {
            return false;
        }
    }

    public boolean verifyNegativeControl(Map<String, Object> r) {
        Map<String, Object> tampered = new LinkedHashMap<>(r);
        tampered.put("action", String.valueOf(r.getOrDefault("action", "")) + "_TAMPERED");
        return !verifyReceipt(tampered);
    }

    public boolean verifyLedgerChain() {
        String expectedPrev = "sha256:0000000000000000000000000000000000000000000000000000000000000000";
        for (Map<String, Object> r : receipts) {
            String prev = String.valueOf(r.getOrDefault("prev_receipt_hash", ""));
            if (!expectedPrev.equals(prev)) {
                return false;
            }
            if (!verifyReceipt(r)) {
                return false;
            }
            expectedPrev = computeReceiptHash(r);
        }
        return true;
    }

    public List<Map<String, Object>> getReceipts() {
        return Collections.unmodifiableList(receipts);
    }

    public Map<String, Object> findReceipt(String idOrHash) {
        if (idOrHash == null || idOrHash.isBlank()) return null;
        String q = idOrHash.trim();
        for (Map<String, Object> r : receipts) {
            if (q.equals(r.get("id")) || q.equals(r.get("receipt_hash"))) {
                return r;
            }
        }
        return null;
    }

    public String getResidentPubKeyHex() {
        return residentPubKeyHex;
    }
}
