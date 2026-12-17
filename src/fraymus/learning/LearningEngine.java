package fraymus.learning;

import fraymus.emotion.EmotionJson;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.MessageDigest;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CopyOnWriteArrayList;

public class LearningEngine {

    public record Hebb(String word, String context, String output, double weight) {
        public String toJson() {
            return String.format(Locale.ROOT, "{\"word\":\"%s\",\"context\":\"%s\",\"output\":\"%s\",\"weight\":%.4f}",
                EmotionJson.esc(word), EmotionJson.esc(context), EmotionJson.esc(output), weight);
        }
    }

    public record Rule(String premise, String premonition, double confidence) {
        public String toJson() {
            return String.format(Locale.ROOT, "{\"premise\":\"%s\",\"premonition\":\"%s\",\"confidence\":%.4f}",
                EmotionJson.esc(premise), EmotionJson.esc(premonition), confidence);
        }
    }

    public record Skill(String name, String code, String hash, String sig, String timestamp) {
        public String toJson() {
            return String.format(Locale.ROOT, "{\"name\":\"%s\",\"code\":\"%s\",\"hash\":\"%s\",\"sig\":\"%s\",\"ts\":\"%s\"}",
                EmotionJson.esc(name), EmotionJson.esc(code), EmotionJson.esc(hash), EmotionJson.esc(sig), timestamp);
        }
    }

    private final Path storageDir;
    private final Path stateFile;
    private final List<Hebb> hebbMemory = new CopyOnWriteArrayList<>();
    private final List<Rule> rules = new CopyOnWriteArrayList<>();
    private final Map<String, Skill> skills = new ConcurrentHashMap<>();
    private final List<Map<String, String>> corrections = new CopyOnWriteArrayList<>();

    public LearningEngine(Path rootDir) {
        this.storageDir = rootDir.resolve("data").resolve("learning");
        this.stateFile = storageDir.resolve("learning_state.json");
        initDefaults();
        load();
    }

    private void initDefaults() {
        hebbMemory.add(new Hebb("fire", "T1", "move_hand", 1.50));
        hebbMemory.add(new Hebb("hand", "T1", "move_hand", 1.50));
        hebbMemory.add(new Hebb("stove", "T1", "move_hand", 1.35));
        hebbMemory.add(new Hebb("rain", "T1", "wet", 1.40));
        hebbMemory.add(new Hebb("storm", "T1", "wet", 1.20));
        hebbMemory.add(new Hebb("unverified", "audit", "challenge", 1.618));

        rules.add(new Rule("fire_near", "danger_burn", 0.95));
        rules.add(new Rule("cloud_dark", "rain_likely", 0.85));
        rules.add(new Rule("unverified_claim", "hallucination_risk", 0.99));
        rules.add(new Rule("negative_control_passes", "verifier_sound", 0.98));

        registerSkillInternal("phi_harmonic_gate", "def gate(val): return val * 1.61803398875", "genesis_sig_001");
    }

    public synchronized void associate(String word, String context, String output, double weight) {
        hebbMemory.removeIf(h -> h.word().equalsIgnoreCase(word) && h.context().equalsIgnoreCase(context));
        hebbMemory.add(new Hebb(word, context, output, weight));
        save();
    }

    public List<Hebb> recall(String word) {
        String w = word.toLowerCase();
        List<Hebb> hits = new ArrayList<>();
        for (Hebb h : hebbMemory) {
            if (h.word().toLowerCase().contains(w) || w.contains(h.word().toLowerCase())) {
                hits.add(h);
            }
        }
        hits.sort((a, b) -> Double.compare(b.weight(), a.weight()));
        return hits;
    }

    public synchronized void addRule(String premise, String premonition, double confidence) {
        rules.removeIf(r -> r.premise().equalsIgnoreCase(premise));
        rules.add(new Rule(premise, premonition, confidence));
        save();
    }

    public List<Rule> queryRules(String premiseQuery) {
        String q = premiseQuery.toLowerCase();
        List<Rule> hits = new ArrayList<>();
        for (Rule r : rules) {
            if (r.premise().toLowerCase().contains(q) || q.contains(r.premise().toLowerCase())) {
                hits.add(r);
            }
        }
        return hits;
    }

    public synchronized Skill registerSkill(String name, String code, String sig) {
        Skill s = registerSkillInternal(name, code, sig);
        save();
        return s;
    }

    private Skill registerSkillInternal(String name, String code, String sig) {
        String hash = sha256(code);
        Skill s = new Skill(name, code, hash, sig != null ? sig : "unsigned", Instant.now().toString());
        skills.put(name, s);
        return s;
    }

    public synchronized void addCorrection(String sentence, String expected, String reason) {
        Map<String, String> m = new LinkedHashMap<>();
        m.put("sentence", sentence);
        m.put("expected", expected);
        m.put("reason", reason);
        m.put("ts", Instant.now().toString());
        corrections.add(m);
        save();
    }

    public void addCorrection(String wrong, String right) {
        addCorrection(wrong, right, "user_teach");
    }

    public void teachWord(String word, String definition) {
        associate(word, "T1", definition, 1.25);
    }

    public void teachRule(String premise, String premonition) {
        addRule(premise, premonition, 0.90);
    }

    public int getHebbCount() { return hebbMemory.size(); }
    public int getRuleCount() { return rules.size(); }
    public int getSkillCount() { return skills.size(); }

    public String recallSummary(String text) {
        if (text == null || text.isBlank()) return "";
        StringBuilder sb = new StringBuilder();
        String[] words = text.toLowerCase().split("[^a-z0-9_]+");
        Set<String> seenHebb = new HashSet<>();
        for (String w : words) {
            if (w.length() < 3) continue;
            for (Hebb h : recall(w)) {
                if (seenHebb.add(h.word())) {
                    sb.append("- ").append(h.word()).append(" -> ").append(h.output()).append(" (w=").append(h.weight()).append(")\n");
                }
            }
        }
        for (Rule r : queryRules(text)) {
            sb.append("- RULE: IF ").append(r.premise()).append(" THEN ").append(r.premonition()).append(" (conf=").append(r.confidence()).append(")\n");
        }
        return sb.toString().trim();
    }

    public List<Hebb> getHebbMemory() { return new ArrayList<>(hebbMemory); }
    public List<Rule> getRules() { return new ArrayList<>(rules); }
    public Collection<Skill> getSkills() { return skills.values(); }
    public List<Map<String, String>> getCorrections() { return new ArrayList<>(corrections); }

    public String toJson() {
        StringBuilder sb = new StringBuilder("{");
        sb.append("\"hebb\":[");
        for (int i = 0; i < hebbMemory.size(); i++) {
            if (i > 0) sb.append(",");
            sb.append(hebbMemory.get(i).toJson());
        }
        sb.append("],\"rules\":[");
        for (int i = 0; i < rules.size(); i++) {
            if (i > 0) sb.append(",");
            sb.append(rules.get(i).toJson());
        }
        sb.append("],\"skills\":[");
        int i = 0;
        for (Skill s : skills.values()) {
            if (i++ > 0) sb.append(",");
            sb.append(s.toJson());
        }
        sb.append("],\"corrections\":[");
        for (int j = 0; j < corrections.size(); j++) {
            if (j > 0) sb.append(",");
            var c = corrections.get(j);
            sb.append(String.format("{\"sentence\":\"%s\",\"expected\":\"%s\",\"reason\":\"%s\",\"ts\":\"%s\"}",
                EmotionJson.esc(c.get("sentence")), EmotionJson.esc(c.get("expected")),
                EmotionJson.esc(c.get("reason")), c.get("ts")));
        }
        sb.append("]}");
        return sb.toString();
    }

    public synchronized void save() {
        try {
            Files.createDirectories(storageDir);
            Files.writeString(stateFile, toJson(), StandardCharsets.UTF_8);
        } catch (IOException ignored) {}
    }

    @SuppressWarnings("unchecked")
    public synchronized void load() {
        if (!Files.exists(stateFile)) return;
        try {
            String content = Files.readString(stateFile, StandardCharsets.UTF_8);
            Object parsed = EmotionJson.parse(content);
            if (parsed instanceof Map<?, ?> m) {
                Map<String, Object> map = (Map<String, Object>) m;
                if (map.get("hebb") instanceof List<?> hl) {
                    for (Object item : hl) {
                        if (item instanceof Map<?, ?> hm) {
                            Map<String, Object> he = (Map<String, Object>) hm;
                            String w = (String) he.get("word");
                            String c = (String) he.get("context");
                            String o = (String) he.get("output");
                            double wt = EmotionJson.num(he.get("weight"), 1.0);
                            if (w != null && o != null) associate(w, c != null ? c : "general", o, wt);
                        }
                    }
                }
                if (map.get("rules") instanceof List<?> rl) {
                    for (Object item : rl) {
                        if (item instanceof Map<?, ?> rm) {
                            Map<String, Object> re = (Map<String, Object>) rm;
                            String p = (String) re.get("premise");
                            String pr = (String) re.get("premonition");
                            double cf = EmotionJson.num(re.get("confidence"), 0.5);
                            if (p != null && pr != null) addRule(p, pr, cf);
                        }
                    }
                }
            }
        } catch (Exception ignored) {}
    }

    private static String sha256(String text) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] bytes = md.digest(text.getBytes(StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder();
            for (byte b : bytes) sb.append(String.format("%02x", b));
            return sb.toString();
        } catch (Exception e) {
            return "0000000000000000";
        }
    }
}
