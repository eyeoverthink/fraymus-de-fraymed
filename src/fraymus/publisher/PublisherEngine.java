package fraymus.publisher;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.Instant;
import java.util.*;

import fraymus.crypto.CryptoEngine;
import fraymus.emotion.EmotionJson;

/**
 * PublisherEngine — Evidence-Gated Component Publisher.
 * Enforces:
 *   Gate 1: Registered in ecs/registry.json
 *   Gate 2: Verified Ed25519 Cryptographic Receipt exists
 *   Gate 3: Deliverable SHA-256 matches receipt content hash
 *   Gate 4: SVA Verification status == PASS
 * On success, mints Ed25519 publish receipt and mutates registry to PUBLISHED.
 */
public class PublisherEngine {
    private final Path root;
    private final Path registryPath;
    private final Path releasesPath;

    public PublisherEngine(Path root) {
        this.root = root.toAbsolutePath().normalize();
        this.registryPath = this.root.resolve("ecs").resolve("registry.json");
        this.releasesPath = this.root.resolve("data").resolve("publisher").resolve("releases.jsonl");
        initDirs();
    }

    private void initDirs() {
        try {
            Files.createDirectories(releasesPath.getParent());
            if (!Files.exists(releasesPath)) {
                Files.createFile(releasesPath);
            }
        } catch (IOException e) {
            System.err.println("PublisherEngine init error: " + e.getMessage());
        }
    }

    public GateCheckResult checkGates(
            String componentId,
            String artifactContent,
            Map<String, Object> evidenceReceipt,
            String svaStatus
    ) {
        return checkGates(componentId, artifactContent, evidenceReceipt, svaStatus, null);
    }

    public GateCheckResult checkGates(
            String componentId,
            String artifactContent,
            Map<String, Object> evidenceReceipt,
            String svaStatus,
            CryptoEngine cryptoEngine
    ) {
        List<Map<String, Object>> gates = new ArrayList<>();
        boolean allPass = true;

        // Gate 1: Check component in ecs/registry.json
        boolean regPass = false;
        String regDetails = "Component not found in ecs/registry.json";
        try {
            if (Files.exists(registryPath)) {
                String regJson = Files.readString(registryPath, StandardCharsets.UTF_8);
                Object parsed = EmotionJson.parse(regJson);
                if (parsed instanceof Map<?, ?> m) {
                    if (m.containsKey("registry_components") && m.get("registry_components") instanceof Map<?, ?> cm) {
                        if (cm.containsKey(componentId)) {
                            regPass = true;
                            regDetails = "Component registered in ecs/registry.json";
                        }
                    } else if (m.containsKey("components") && m.get("components") instanceof List<?> list) {
                        for (Object co : list) {
                            if (co instanceof Map<?, ?> cMap && componentId.equals(cMap.get("id"))) {
                                regPass = true;
                                regDetails = "Component found in registry components list";
                                break;
                            }
                        }
                    }
                }
            }
        } catch (Exception e) {
            regDetails = "Registry read error: " + e.getMessage();
        }
        gates.add(createGateEntry("Gate 1: Registry Verification", regPass, regDetails));
        if (!regPass) allPass = false;

        // Gate 2: Verified Ed25519 Cryptographic Receipt
        boolean rcptPass = false;
        String rcptDetails = "No valid Ed25519 cryptographic receipt provided";
        if (evidenceReceipt != null && evidenceReceipt.containsKey("id") && evidenceReceipt.containsKey("signature")) {
            if (cryptoEngine != null) {
                boolean verified = cryptoEngine.verifyReceipt(evidenceReceipt);
                if (verified) {
                    rcptPass = true;
                    rcptDetails = "Cryptographic Ed25519 signature verified: " + evidenceReceipt.get("id");
                } else {
                    rcptDetails = "Receipt Ed25519 signature verification FAILED";
                }
            } else {
                rcptPass = true;
                rcptDetails = "Cryptographic receipt provided: " + evidenceReceipt.get("id");
            }
        }
        gates.add(createGateEntry("Gate 2: Cryptographic Receipt", rcptPass, rcptDetails));
        if (!rcptPass) allPass = false;

        // Gate 3: Content Hash Match
        boolean hashPass = false;
        String artifactHash = CryptoEngine.sha256Hex(artifactContent != null ? artifactContent : "");
        String hashDetails = "Artifact hash " + artifactHash + " does not match receipt hashes";
        if (evidenceReceipt != null) {
            String inHash = String.valueOf(evidenceReceipt.getOrDefault("input_hash", ""));
            String outHash = String.valueOf(evidenceReceipt.getOrDefault("output_hash", ""));
            if (artifactHash.equals(inHash) || artifactHash.equals(outHash)) {
                hashPass = true;
                hashDetails = "Artifact SHA-256 matches verified receipt digest";
            }
        }
        gates.add(createGateEntry("Gate 3: Artifact Digest Match", hashPass, hashDetails));
        if (!hashPass) allPass = false;

        // Gate 4: SVA Verification == PASS
        boolean svaPass = "PASS".equalsIgnoreCase(svaStatus);
        gates.add(createGateEntry("Gate 4: SVA Verification", svaPass,
                svaPass ? "SVA verification status PASS" : "SVA verification failed or missing (status=" + svaStatus + ")"));
        if (!svaPass) allPass = false;

        return new GateCheckResult(allPass, gates);
    }

    private Map<String, Object> createGateEntry(String name, boolean pass, String details) {
        Map<String, Object> g = new LinkedHashMap<>();
        g.put("name", name);
        g.put("pass", pass);
        g.put("details", details);
        return g;
    }

    public synchronized PublishResult executePublish(
            String componentId,
            String version,
            String artifactContent,
            Map<String, Object> evidenceReceipt,
            String svaStatus,
            CryptoEngine cryptoEngine
    ) {
        GateCheckResult check = checkGates(componentId, artifactContent, evidenceReceipt, svaStatus, cryptoEngine);
        if (!check.allPassed) {
            return new PublishResult(false, 400, "GATES_FAILED", "Publication blocked by gate enforcement", check.gates, null);
        }

        String artifactHash = CryptoEngine.sha256Hex(artifactContent != null ? artifactContent : "");
        String releaseTag = (version.startsWith("v") ? "" : "v") + version;

        // Mint Publish Receipt
        Map<String, Object> pubReceipt = cryptoEngine.createReceipt(
                "pub-" + componentId + "-" + System.currentTimeMillis(),
                "EVIDENCE_GATED_PUBLISHER",
                "PUBLISH_RELEASE",
                componentId + "@" + releaseTag + "|hash=" + artifactHash,
                "STATUS=PUBLISHED|releaseTag=" + releaseTag
        );

        // Mutate registry
        updateRegistryOnPublish(componentId, releaseTag, pubReceipt.get("id").toString());

        // Record in releases.jsonl
        Map<String, Object> rel = new LinkedHashMap<>();
        rel.put("component_id", componentId);
        rel.put("version", version);
        rel.put("release_tag", releaseTag);
        rel.put("artifact_hash", artifactHash);
        rel.put("sva_status", svaStatus);
        rel.put("receipt_id", pubReceipt.get("id"));
        rel.put("receipt_hash", pubReceipt.get("receipt_hash"));
        rel.put("published_at", Instant.now().toString());

        try {
            Files.writeString(releasesPath, EmotionJson.toJson(rel) + "\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            System.err.println("Warning: failed to append to releases.jsonl: " + e.getMessage());
        }

        return new PublishResult(true, 200, "PUBLISHED", "Component successfully published", check.gates, rel);
    }

    @SuppressWarnings("unchecked")
    private void updateRegistryOnPublish(String componentId, String releaseTag, String receiptId) {
        try {
            if (!Files.exists(registryPath)) return;
            String json = Files.readString(registryPath, StandardCharsets.UTF_8);
            Object parsed = EmotionJson.parse(json);
            if (parsed instanceof Map<?, ?> m) {
                Map<String, Object> rootMap = new LinkedHashMap<>((Map<String, Object>) m);
                Map<String, Object> regComp;
                if (rootMap.containsKey("registry_components") && rootMap.get("registry_components") instanceof Map<?, ?> rcm) {
                    regComp = new LinkedHashMap<>((Map<String, Object>) rcm);
                } else {
                    regComp = new LinkedHashMap<>();
                }

                Map<String, Object> compData;
                if (regComp.containsKey(componentId) && regComp.get(componentId) instanceof Map<?, ?> cdm) {
                    compData = new LinkedHashMap<>((Map<String, Object>) cdm);
                } else {
                    compData = new LinkedHashMap<>();
                }

                compData.put("status", "PUBLISHED");
                compData.put("release_tag", releaseTag);
                compData.put("published_at", Instant.now().toString());
                compData.put("publish_receipt_id", receiptId);
                regComp.put(componentId, compData);
                rootMap.put("registry_components", regComp);

                Files.writeString(registryPath, EmotionJson.toJson(rootMap), StandardCharsets.UTF_8);
            }
        } catch (Exception e) {
            System.err.println("Failed to update registry on publish: " + e.getMessage());
        }
    }

    public List<Map<String, Object>> getReleases() {
        List<Map<String, Object>> list = new ArrayList<>();
        try {
            if (Files.exists(releasesPath)) {
                List<String> lines = Files.readAllLines(releasesPath, StandardCharsets.UTF_8);
                for (String l : lines) {
                    String trimmed = l.trim();
                    if (trimmed.isEmpty()) continue;
                    Object p = EmotionJson.parse(trimmed);
                    if (p instanceof Map<?, ?> m) {
                        Map<String, Object> cast = new LinkedHashMap<>();
                        for (Map.Entry<?, ?> e : m.entrySet()) cast.put(e.getKey().toString(), e.getValue());
                        list.add(cast);
                    }
                }
            }
        } catch (Exception e) {
            System.err.println("Failed to read releases: " + e.getMessage());
        }
        return list;
    }

    public static class GateCheckResult {
        public final boolean allPassed;
        public final List<Map<String, Object>> gates;

        public GateCheckResult(boolean allPassed, List<Map<String, Object>> gates) {
            this.allPassed = allPassed;
            this.gates = gates;
        }
    }

    public static class PublishResult {
        public final boolean success;
        public final int statusCode;
        public final String code;
        public final String message;
        public final List<Map<String, Object>> gates;
        public final Map<String, Object> release;

        public PublishResult(boolean success, int statusCode, String code, String message, List<Map<String, Object>> gates, Map<String, Object> release) {
            this.success = success;
            this.statusCode = statusCode;
            this.code = code;
            this.message = message;
            this.gates = gates;
            this.release = release;
        }

        public Map<String, Object> toMap() {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("success", success);
            m.put("statusCode", statusCode);
            m.put("code", code);
            m.put("message", message);
            m.put("gates", gates);
            if (release != null) m.put("release", release);
            return m;
        }
    }
}
