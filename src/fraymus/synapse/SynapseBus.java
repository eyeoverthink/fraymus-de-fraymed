package fraymus.synapse;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.Duration;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

import fraymus.emotion.EmotionJson;

/**
 * SynapseBus — Durable outbox, lease fencing, retry/dead-letter, multi-agency
 * routing (COR, NEX, KAI, VEX, AUM), and honest Ollama health probe.
 */
public class SynapseBus {
    public static final String[] AGENCIES = {"COR", "NEX", "KAI", "VEX", "AUM"};

    private final Path root;
    private final Path outboxPath;
    private final Path sessionsPath;

    private final List<Map<String, Object>> messages = new ArrayList<>();
    private final Map<String, Map<String, Object>> agencySessions = new LinkedHashMap<>();

    // Mock probe hook for offline/deterministic test suites
    private Boolean mockOllamaConnected = null;
    private List<String> mockOllamaModels = null;
    private Long mockOllamaLatency = null;

    public SynapseBus(Path root) {
        this.root = root;
        this.outboxPath = root.resolve("data").resolve("synapse").resolve("outbox.jsonl");
        this.sessionsPath = root.resolve("data").resolve("synapse").resolve("agency_sessions.json");
        initStorage();
    }

    private synchronized void initStorage() {
        try {
            Files.createDirectories(outboxPath.getParent());

            // Initialize or load agency sessions
            if (Files.exists(sessionsPath)) {
                String content = Files.readString(sessionsPath, StandardCharsets.UTF_8);
                Object parsed = EmotionJson.parse(content);
                if (parsed instanceof Map<?, ?> m) {
                    for (Map.Entry<?, ?> e : m.entrySet()) {
                        if (e.getValue() instanceof Map<?, ?> sm) {
                            Map<String, Object> cast = new LinkedHashMap<>();
                            for (Map.Entry<?, ?> se : sm.entrySet()) {
                                cast.put(se.getKey().toString(), se.getValue());
                            }
                            agencySessions.put(e.getKey().toString().toUpperCase(Locale.ROOT), cast);
                        }
                    }
                }
            }

            // Ensure all 5 agencies have persistent default sessions
            Map<String, String> roles = Map.of(
                "COR", "Coordinator",
                "NEX", "Neural Router",
                "KAI", "Knowledge",
                "VEX", "Vision & Syntax",
                "AUM", "Audio & Signal"
            );
            for (String agency : AGENCIES) {
                if (!agencySessions.containsKey(agency)) {
                    Map<String, Object> s = new LinkedHashMap<>();
                    s.put("agency", agency);
                    s.put("role", roles.getOrDefault(agency, "Agent"));
                    s.put("status", "ACTIVE");
                    s.put("last_seen", Instant.now().toString());
                    s.put("messages_sent", 0);
                    s.put("messages_received", 0);
                    agencySessions.put(agency, s);
                }
            }
            saveAgencySessions();

            // Load outbox messages recovering from any trailing or truncated lines
            if (Files.exists(outboxPath)) {
                List<String> lines = Files.readAllLines(outboxPath, StandardCharsets.UTF_8);
                for (String line : lines) {
                    String trimmed = line.trim();
                    if (trimmed.isEmpty()) continue;
                    try {
                        Object parsed = EmotionJson.parse(trimmed);
                        if (parsed instanceof Map<?, ?> m) {
                            Map<String, Object> cast = new LinkedHashMap<>();
                            for (Map.Entry<?, ?> e : m.entrySet()) {
                                cast.put(e.getKey().toString(), e.getValue());
                            }
                            messages.add(cast);
                        }
                    } catch (Exception ex) {
                        System.err.println("Warning: skipped malformed outbox line: " + ex.getMessage());
                    }
                }
            } else {
                Files.createFile(outboxPath);
            }
        } catch (Exception e) {
            System.err.println("SynapseBus init error: " + e.getMessage());
        }
    }

    private void saveAgencySessions() {
        try {
            Files.writeString(sessionsPath, EmotionJson.toJson(agencySessions), StandardCharsets.UTF_8);
        } catch (IOException e) {
            System.err.println("Failed to persist agency sessions: " + e.getMessage());
        }
    }

    private synchronized void persistOutbox() {
        try {
            StringBuilder sb = new StringBuilder();
            for (Map<String, Object> m : messages) {
                sb.append(EmotionJson.toJson(m)).append("\n");
            }
            Files.writeString(outboxPath, sb.toString(), StandardCharsets.UTF_8);
        } catch (IOException e) {
            throw new RuntimeException("Durable outbox persistence failed: " + e.getMessage(), e);
        }
    }

    public synchronized Map<String, Object> sendMessage(
            String fromAgency,
            String toAgency,
            String packetType,
            Object payload,
            String priority,
            Long deadlineMs
    ) {
        String from = fromAgency != null ? fromAgency.toUpperCase(Locale.ROOT) : "COR";
        String to = toAgency != null ? toAgency.toUpperCase(Locale.ROOT) : "NEX";
        String type = packetType != null ? packetType.toUpperCase(Locale.ROOT) : "DATA";
        String prio = priority != null ? priority.toUpperCase(Locale.ROOT) : "NORMAL";
        long now = System.currentTimeMillis();
        long deadline = deadlineMs != null && deadlineMs > 0 ? deadlineMs : (now + 60000L);

        String id = "msg-" + now + "-" + UUID.randomUUID().toString().substring(0, 8);
        String corrId = UUID.randomUUID().toString();

        Map<String, Object> msg = new LinkedHashMap<>();
        msg.put("id", id);
        msg.put("correlation_id", corrId);
        msg.put("from_agency", from);
        msg.put("to_agency", to);
        msg.put("packet_type", type);
        msg.put("payload", payload);
        msg.put("priority", prio);
        msg.put("deadline_ms", deadline);
        msg.put("status", "QUEUED");
        msg.put("lease_token", null);
        msg.put("lease_expires_at", 0L);
        msg.put("retries", 0);
        msg.put("max_retries", 3);
        msg.put("dead_letter_reason", null);
        msg.put("created_at", Instant.now().toString());
        msg.put("updated_at", Instant.now().toString());

        messages.add(msg);
        persistOutbox();

        // Update agency stats
        if (agencySessions.containsKey(from)) {
            Map<String, Object> s = agencySessions.get(from);
            int sent = s.containsKey("messages_sent") && s.get("messages_sent") instanceof Number n ? n.intValue() : 0;
            s.put("messages_sent", sent + 1);
            s.put("last_seen", Instant.now().toString());
            s.put("status", "ACTIVE");
            saveAgencySessions();
        }

        return msg;
    }

    public synchronized List<Map<String, Object>> pollMessages(String agencyId, int maxMessages, long leaseDurationMs) {
        String agency = agencyId != null ? agencyId.toUpperCase(Locale.ROOT) : "COR";
        long now = System.currentTimeMillis();
        long leaseDuration = leaseDurationMs > 0 ? leaseDurationMs : 15000L;
        int limit = maxMessages > 0 ? maxMessages : 10;

        List<Map<String, Object>> claimed = new ArrayList<>();
        boolean mutated = false;

        for (Map<String, Object> m : messages) {
            if (claimed.size() >= limit) break;

            String to = String.valueOf(m.getOrDefault("to_agency", ""));
            if (!to.equalsIgnoreCase(agency) && !to.equalsIgnoreCase("BROADCAST")) {
                continue;
            }

            String status = String.valueOf(m.getOrDefault("status", ""));
            long leaseExpires = m.containsKey("lease_expires_at") && m.get("lease_expires_at") instanceof Number n ? n.longValue() : 0L;
            int retries = m.containsKey("retries") && m.get("retries") instanceof Number n ? n.intValue() : 0;
            int maxRetries = m.containsKey("max_retries") && m.get("max_retries") instanceof Number n ? n.intValue() : 3;

            boolean isEligible = "QUEUED".equals(status) || ("CLAIMED".equals(status) && now > leaseExpires);
            if (isEligible) {
                if (retries >= maxRetries) {
                    m.put("status", "DEAD_LETTER");
                    m.put("dead_letter_reason", "MAX_RETRIES_EXCEEDED");
                    m.put("updated_at", Instant.now().toString());
                    mutated = true;
                    continue;
                }

                String leaseToken = UUID.randomUUID().toString();
                m.put("status", "CLAIMED");
                m.put("lease_token", leaseToken);
                m.put("lease_expires_at", now + leaseDuration);
                m.put("retries", retries + 1);
                m.put("updated_at", Instant.now().toString());
                claimed.add(new LinkedHashMap<>(m));
                mutated = true;
            }
        }

        if (mutated) {
            persistOutbox();
        }

        if (agencySessions.containsKey(agency)) {
            Map<String, Object> s = agencySessions.get(agency);
            int rcvd = s.containsKey("messages_received") && s.get("messages_received") instanceof Number n ? n.intValue() : 0;
            s.put("messages_received", rcvd + claimed.size());
            s.put("last_seen", Instant.now().toString());
            s.put("status", "ACTIVE");
            saveAgencySessions();
        }

        return claimed;
    }

    public synchronized boolean acknowledgeMessage(String messageId, String leaseToken) {
        if (messageId == null || leaseToken == null) return false;
        long now = System.currentTimeMillis();

        for (Map<String, Object> m : messages) {
            if (messageId.equals(m.get("id"))) {
                String token = String.valueOf(m.getOrDefault("lease_token", ""));
                long expires = m.containsKey("lease_expires_at") && m.get("lease_expires_at") instanceof Number n ? n.longValue() : 0L;
                String status = String.valueOf(m.getOrDefault("status", ""));

                if ("CLAIMED".equals(status) && leaseToken.equals(token) && now <= expires) {
                    m.put("status", "ACKNOWLEDGED");
                    m.put("updated_at", Instant.now().toString());
                    persistOutbox();
                    return true;
                }
                return false;
            }
        }
        return false;
    }

    public synchronized boolean deadLetterMessage(String messageId, String reason) {
        for (Map<String, Object> m : messages) {
            if (messageId.equals(m.get("id"))) {
                m.put("status", "DEAD_LETTER");
                m.put("dead_letter_reason", reason != null ? reason : "MANUAL_REJECTION");
                m.put("updated_at", Instant.now().toString());
                persistOutbox();
                return true;
            }
        }
        return false;
    }

    public synchronized boolean replayDeadLetter(String messageId) {
        for (Map<String, Object> m : messages) {
            if (messageId.equals(m.get("id"))) {
                m.put("status", "QUEUED");
                m.put("retries", 0);
                m.put("dead_letter_reason", null);
                m.put("lease_token", null);
                m.put("lease_expires_at", 0L);
                m.put("updated_at", Instant.now().toString());
                persistOutbox();
                return true;
            }
        }
        return false;
    }

    /**
     * Lists messages for browsing/inspection without claiming a lease.
     */
    public synchronized List<Map<String, Object>> listMessages(String agencyFilter, String statusFilter, int limit) {
        List<Map<String, Object>> out = new ArrayList<>();
        int max = limit > 0 ? limit : 100;
        for (int i = messages.size() - 1; i >= 0 && out.size() < max; i--) {
            Map<String, Object> m = messages.get(i);
            if (agencyFilter != null && !agencyFilter.isBlank()) {
                String to = String.valueOf(m.getOrDefault("to_agency", ""));
                String from = String.valueOf(m.getOrDefault("from_agency", ""));
                if (!to.equalsIgnoreCase(agencyFilter) && !from.equalsIgnoreCase(agencyFilter)) {
                    continue;
                }
            }
            if (statusFilter != null && !statusFilter.isBlank()) {
                String status = String.valueOf(m.getOrDefault("status", ""));
                if (!status.equalsIgnoreCase(statusFilter)) {
                    continue;
                }
            }
            out.add(new LinkedHashMap<>(m));
        }
        return out;
    }

    public synchronized List<Map<String, Object>> getMessages(String statusFilter) {
        if (statusFilter == null || statusFilter.isBlank()) {
            return Collections.unmodifiableList(messages);
        }
        List<Map<String, Object>> filtered = new ArrayList<>();
        for (Map<String, Object> m : messages) {
            if (statusFilter.equalsIgnoreCase(String.valueOf(m.getOrDefault("status", "")))) {
                filtered.add(m);
            }
        }
        return filtered;
    }

    public synchronized Map<String, Map<String, Object>> getAgencySessions() {
        return Collections.unmodifiableMap(agencySessions);
    }

    public synchronized void setAgencyStatus(String agency, String status) {
        String ag = agency.toUpperCase(Locale.ROOT);
        if (agencySessions.containsKey(ag)) {
            agencySessions.get(ag).put("status", status.toUpperCase(Locale.ROOT));
            agencySessions.get(ag).put("last_seen", Instant.now().toString());
            saveAgencySessions();
        }
    }

    public void setMockOllama(Boolean connected, List<String> models, Long latency) {
        this.mockOllamaConnected = connected;
        this.mockOllamaModels = models;
        this.mockOllamaLatency = latency;
    }

    public Map<String, Object> probeOllamaHealth(String optionalUrl) {
        if (mockOllamaConnected != null) {
            Map<String, Object> res = new LinkedHashMap<>();
            res.put("ollama_connected", mockOllamaConnected);
            res.put("status", mockOllamaConnected ? "ONLINE" : "OFFLINE");
            res.put("endpoint", optionalUrl != null ? optionalUrl : "http://localhost:11434");
            res.put("latency_ms", mockOllamaLatency != null ? mockOllamaLatency : (mockOllamaConnected ? 12L : -1L));
            res.put("models", mockOllamaModels != null ? mockOllamaModels : (mockOllamaConnected ? List.of("gpt-oss:120b", "llama3.1:latest") : List.of()));
            res.put("fabricated_tokens", false);
            res.put("message", mockOllamaConnected
                    ? "Ollama service connected and healthy"
                    : "LLM Spine in sovereign offline mode - no tokens fabricated");
            return res;
        }

        String targetUrl = optionalUrl != null && !optionalUrl.isBlank() ? optionalUrl : "http://localhost:11434/api/tags";
        Map<String, Object> res = new LinkedHashMap<>();
        res.put("endpoint", targetUrl);

        long start = System.currentTimeMillis();
        try {
            HttpClient client = HttpClient.newBuilder()
                    .connectTimeout(Duration.ofMillis(1200))
                    .build();
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(targetUrl))
                    .timeout(Duration.ofMillis(2000))
                    .GET()
                    .build();
            HttpResponse<String> resp = client.send(request, HttpResponse.BodyHandlers.ofString());
            long elapsed = System.currentTimeMillis() - start;

            if (resp.statusCode() >= 200 && resp.statusCode() < 300) {
                res.put("ollama_connected", true);
                res.put("status", "ONLINE");
                res.put("latency_ms", elapsed);
                res.put("fabricated_tokens", false);
                List<String> models = new ArrayList<>();
                try {
                    Object parsed = EmotionJson.parse(resp.body());
                    if (parsed instanceof Map<?, ?> m && m.get("models") instanceof List<?> list) {
                        for (Object item : list) {
                            if (item instanceof Map<?, ?> mm && mm.containsKey("name")) {
                                models.add(mm.get("name").toString());
                            }
                        }
                    }
                } catch (Exception ignored) {}
                res.put("models", models);
                res.put("message", "Ollama service reachable (" + models.size() + " models listed)");
            } else {
                res.put("ollama_connected", false);
                res.put("status", "OFFLINE");
                res.put("latency_ms", elapsed);
                res.put("fabricated_tokens", false);
                res.put("models", List.of());
                res.put("message", "Ollama returned HTTP " + resp.statusCode());
            }
        } catch (Exception e) {
            long elapsed = System.currentTimeMillis() - start;
            res.put("ollama_connected", false);
            res.put("status", "OFFLINE");
            res.put("latency_ms", elapsed);
            res.put("fabricated_tokens", false);
            res.put("models", List.of());
            res.put("message", "LLM Spine in sovereign offline mode - no tokens fabricated: " + e.getMessage());
        }

        return res;
    }
}
