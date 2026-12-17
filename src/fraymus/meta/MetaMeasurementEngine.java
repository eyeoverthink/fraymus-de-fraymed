package fraymus.meta;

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
 * MetaMeasurementEngine — Quantitative measurement and benchmarking for Meta Layer evolutions.
 * Compares candidate vs baseline metrics under strict numerical thresholds and records
 * promotion/rejection decisions with cryptographic receipts.
 */
public class MetaMeasurementEngine {
    private final Path root;
    private final Path baselinesPath;
    private final Path evaluationsPath;

    private final Map<String, Map<String, Object>> baselines = new LinkedHashMap<>();
    private final List<Map<String, Object>> evaluations = new ArrayList<>();

    public MetaMeasurementEngine(Path root) {
        this.root = root.toAbsolutePath().normalize();
        this.baselinesPath = this.root.resolve("data").resolve("meta").resolve("baselines.json");
        this.evaluationsPath = this.root.resolve("data").resolve("meta").resolve("evaluations.jsonl");
        initStorage();
    }

    private synchronized void initStorage() {
        try {
            Files.createDirectories(baselinesPath.getParent());

            if (Files.exists(baselinesPath)) {
                String content = Files.readString(baselinesPath, StandardCharsets.UTF_8);
                Object p = EmotionJson.parse(content);
                if (p instanceof Map<?, ?> m) {
                    for (Map.Entry<?, ?> e : m.entrySet()) {
                        if (e.getValue() instanceof Map<?, ?> bm) {
                            Map<String, Object> cast = new LinkedHashMap<>();
                            for (Map.Entry<?, ?> bme : bm.entrySet()) {
                                cast.put(bme.getKey().toString(), bme.getValue());
                            }
                            baselines.put(e.getKey().toString(), cast);
                        }
                    }
                }
            } else {
                initDefaultBaselines();
            }

            if (Files.exists(evaluationsPath)) {
                List<String> lines = Files.readAllLines(evaluationsPath, StandardCharsets.UTF_8);
                for (String l : lines) {
                    String trimmed = l.trim();
                    if (trimmed.isEmpty()) continue;
                    Object ep = EmotionJson.parse(trimmed);
                    if (ep instanceof Map<?, ?> em) {
                        Map<String, Object> cast = new LinkedHashMap<>();
                        for (Map.Entry<?, ?> eme : em.entrySet()) cast.put(eme.getKey().toString(), eme.getValue());
                        evaluations.add(cast);
                    }
                }
            } else {
                Files.createFile(evaluationsPath);
            }
        } catch (Exception e) {
            System.err.println("MetaMeasurementEngine init error: " + e.getMessage());
        }
    }

    private void initDefaultBaselines() {
        baselines.put("rea.prompt_forge", createMetricMap(38.0, 99.1, 1420.0, 1024.0));
        baselines.put("rea.component_registry", createMetricMap(22.0, 100.0, 3100.0, 512.0));
        baselines.put("rea.unified_synapse", createMetricMap(15.0, 99.8, 4800.0, 1536.0));
        baselines.put("rea.agency_session_cor", createMetricMap(45.0, 98.5, 950.0, 2048.0));
        baselines.put("rea.sva_gate", createMetricMap(30.0, 99.5, 2100.0, 1024.0));
        saveBaselines();
    }

    private Map<String, Object> createMetricMap(double latency, double accuracy, double throughput, double memory) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("latency_ms", latency);
        m.put("accuracy_pct", accuracy);
        m.put("throughput_ops_sec", throughput);
        m.put("memory_kb", memory);
        m.put("updated_at", Instant.now().toString());
        return m;
    }

    private void saveBaselines() {
        try {
            Files.writeString(baselinesPath, EmotionJson.toJson(baselines), StandardCharsets.UTF_8);
        } catch (IOException e) {
            System.err.println("Failed to save baselines: " + e.getMessage());
        }
    }

    public synchronized Map<String, Map<String, Object>> getBaselines() {
        return Collections.unmodifiableMap(baselines);
    }

    public synchronized void setBaseline(String component, double latency, double accuracy, double throughput, double memory) {
        baselines.put(component, createMetricMap(latency, accuracy, throughput, memory));
        saveBaselines();
    }

    public synchronized EvaluationResult evaluateCandidate(
            String component,
            double candLatency,
            double candAccuracy,
            double candThroughput,
            double candMemory,
            CryptoEngine cryptoEngine
    ) {
        Map<String, Object> base = baselines.getOrDefault(component, createMetricMap(50.0, 95.0, 1000.0, 2048.0));

        double baseLatency = ((Number) base.get("latency_ms")).doubleValue();
        double baseAccuracy = ((Number) base.get("accuracy_pct")).doubleValue();
        double baseThroughput = ((Number) base.get("throughput_ops_sec")).doubleValue();
        double baseMemory = ((Number) base.get("memory_kb")).doubleValue();

        // Strict thresholds:
        // 1. Latency no worse than 1.15x baseline
        boolean latencyPass = candLatency <= baseLatency * 1.15;
        // 2. Accuracy no worse than baseline (allow tiny 0.1% tolerance)
        boolean accuracyPass = candAccuracy >= (baseAccuracy - 0.1);
        // 3. Throughput at least 0.85x baseline
        boolean throughputPass = candThroughput >= baseThroughput * 0.85;
        // 4. Memory no worse than 1.25x baseline
        boolean memoryPass = candMemory <= baseMemory * 1.25;

        boolean pass = latencyPass && accuracyPass && throughputPass && memoryPass;
        String verdict = pass ? "PROMOTED" : "REJECTED";

        Map<String, Object> metrics = new LinkedHashMap<>();
        metrics.put("latency", Map.of("baseline", baseLatency, "candidate", candLatency, "pass", latencyPass));
        metrics.put("accuracy", Map.of("baseline", baseAccuracy, "candidate", candAccuracy, "pass", accuracyPass));
        metrics.put("throughput", Map.of("baseline", baseThroughput, "candidate", candThroughput, "pass", throughputPass));
        metrics.put("memory", Map.of("baseline", baseMemory, "candidate", candMemory, "pass", memoryPass));

        String evalId = "eval-" + System.currentTimeMillis();
        Map<String, Object> rcpt = cryptoEngine.createReceipt(
                evalId,
                "META_MEASUREMENT_ENGINE",
                "EVALUATE_BENCHMARKS",
                component + "|candLat=" + candLatency + "|candAcc=" + candAccuracy,
                verdict + "|pass=" + pass
        );

        Map<String, Object> record = new LinkedHashMap<>();
        record.put("id", evalId);
        record.put("component", component);
        record.put("verdict", verdict);
        record.put("promoted", pass);
        record.put("metrics", metrics);
        record.put("receipt_id", rcpt.get("id"));
        record.put("receipt_hash", rcpt.get("receipt_hash"));
        record.put("timestamp", Instant.now().toString());

        evaluations.add(record);

        try {
            Files.writeString(evaluationsPath, EmotionJson.toJson(record) + "\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            System.err.println("Warning: failed to append evaluation: " + e.getMessage());
        }

        // If promoted, advance baseline to new performance levels
        if (pass) {
            baselines.put(component, createMetricMap(candLatency, candAccuracy, candThroughput, candMemory));
            saveBaselines();
        }

        return new EvaluationResult(pass, verdict, record, rcpt);
    }

    public synchronized List<Map<String, Object>> getEvaluations() {
        return Collections.unmodifiableList(evaluations);
    }

    public static class EvaluationResult {
        public final boolean promoted;
        public final String verdict;
        public final Map<String, Object> record;
        public final Map<String, Object> receipt;

        public EvaluationResult(boolean promoted, String verdict, Map<String, Object> record, Map<String, Object> receipt) {
            this.promoted = promoted;
            this.verdict = verdict;
            this.record = record;
            this.receipt = receipt;
        }

        public Map<String, Object> toMap() {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("promoted", promoted);
            m.put("verdict", verdict);
            m.put("record", record);
            m.put("receipt", receipt);
            return m;
        }
    }
}
