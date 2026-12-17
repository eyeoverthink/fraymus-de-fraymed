package fraymus.logic;

import fraymus.emotion.EmotionEngine;
import fraymus.emotion.EmotionJson;
import fraymus.emotion.MicroEmotionDetector;
import fraymus.persona.Persona;

import java.util.*;

/**
 * ⚡ FRAYMUS DECISION ENGINE
 * First-class Predicate / Choice / Score cognitive routing primitives.
 * Modulated by active Persona traits (rigor, skepticism, empathy, chaos)
 * and 7-layer EmotionEngine dials (trust_weight, risk_budget, focus, patience).
 */
public class DecisionEngine {

    public enum DecisionType {
        PREDICATE,
        CHOICE,
        SCORE
    }

    public static class DecisionNode {
        public String id;
        public DecisionType type;
        public String statement;         // for PREDICATE
        public List<String> options;     // for CHOICE
        public String criteria;          // for SCORE
        public double minScore = 1.0;
        public double maxScore = 10.0;
        public String condition;         // conditional gate e.g. "d1.decision == true"

        public DecisionNode(String id, DecisionType type) {
            this.id = id;
            this.type = type;
        }
    }

    public static class DecisionResult {
        public String id;
        public DecisionType type;
        public boolean executed = true;
        public String skippedReason = null;
        public double confidence;
        public boolean booleanDecision;   // for PREDICATE
        public String selectedChoice;     // for CHOICE
        public Map<String, Double> choiceScores; // for CHOICE
        public double numericScore;       // for SCORE
        public double normalizedScore;    // 0.0 to 1.0
        public double thresholdApplied;
        public String reasoning;
        public Map<String, Object> modulation;

        public String toJson() {
            StringBuilder sb = new StringBuilder("{");
            sb.append("\"id\":\"").append(EmotionJson.esc(id)).append("\",");
            sb.append("\"type\":\"").append(type.name().toLowerCase(Locale.ROOT)).append("\",");
            sb.append("\"executed\":").append(executed).append(",");
            if (skippedReason != null) {
                sb.append("\"skipped_reason\":\"").append(EmotionJson.esc(skippedReason)).append("\",");
            }
            sb.append("\"confidence\":").append(String.format(Locale.ROOT, "%.4f", confidence)).append(",");
            if (type == DecisionType.PREDICATE) {
                sb.append("\"decision\":").append(booleanDecision).append(",");
                sb.append("\"threshold\":").append(String.format(Locale.ROOT, "%.4f", thresholdApplied)).append(",");
            } else if (type == DecisionType.CHOICE) {
                sb.append("\"selected\":\"").append(EmotionJson.esc(selectedChoice != null ? selectedChoice : "")).append("\",");
                sb.append("\"choice_scores\":{");
                if (choiceScores != null) {
                    int i = 0;
                    for (var e : choiceScores.entrySet()) {
                        if (i++ > 0) sb.append(",");
                        sb.append("\"").append(EmotionJson.esc(e.getKey())).append("\":").append(String.format(Locale.ROOT, "%.4f", e.getValue()));
                    }
                }
                sb.append("},");
            } else if (type == DecisionType.SCORE) {
                sb.append("\"score\":").append(String.format(Locale.ROOT, "%.2f", numericScore)).append(",");
                sb.append("\"normalized\":").append(String.format(Locale.ROOT, "%.4f", normalizedScore)).append(",");
            }
            sb.append("\"reasoning\":\"").append(EmotionJson.esc(reasoning != null ? reasoning : "")).append("\",");
            sb.append("\"modulation\":{");
            if (modulation != null) {
                int i = 0;
                for (var e : modulation.entrySet()) {
                    if (i++ > 0) sb.append(",");
                    sb.append("\"").append(EmotionJson.esc(e.getKey())).append("\":");
                    if (e.getValue() instanceof Number n) {
                        sb.append(String.format(Locale.ROOT, "%.4f", n.doubleValue()));
                    } else {
                        sb.append("\"").append(EmotionJson.esc(String.valueOf(e.getValue()))).append("\"");
                    }
                }
            }
            sb.append("}}");
            return sb.toString();
        }
    }

    /**
     * Evaluates a single decision node against input evidence with persona and emotion dial modulation.
     */
    public static DecisionResult evaluate(DecisionNode node, String input, EmotionEngine emotion, Persona persona) {
        DecisionResult res = new DecisionResult();
        res.id = node.id != null ? node.id : "decision_1";
        res.type = node.type;

        // Extract emotional telemetry
        Map<String, Object> dials = emotion != null ? emotion.stateMap() : Collections.emptyMap();
        Map<?, ?> dMap = dials.get("dials") instanceof Map<?, ?> ? (Map<?, ?>) dials.get("dials") : Collections.emptyMap();
        double trustWeight = getDouble(dMap, "trust_weight", 0.50);
        double riskBudget = getDouble(dMap, "risk_budget", 0.50);
        double focus = getDouble(dMap, "focus", 0.50);
        double patience = getDouble(dMap, "patience", 0.50);

        // Persona traits
        int rigor = persona != null && persona.traits.containsKey("rigor") ? persona.traits.get("rigor") : 50;
        int skepticism = persona != null && persona.traits.containsKey("skepticism") ? persona.traits.get("skepticism") : 50;
        int empathy = persona != null && persona.traits.containsKey("empathy") ? persona.traits.get("empathy") : 50;
        int chaos = persona != null && persona.traits.containsKey("chaos") ? persona.traits.get("chaos") : 50;

        res.modulation = new LinkedHashMap<>();
        res.modulation.put("persona", persona != null ? persona.name : "DREAMER_PRIME");
        res.modulation.put("rigor", rigor);
        res.modulation.put("skepticism", skepticism);
        res.modulation.put("trust_weight", trustWeight);
        res.modulation.put("risk_budget", riskBudget);
        res.modulation.put("patience", patience);

        MicroEmotionDetector.DetectionResult det = MicroEmotionDetector.detect(input);

        if (node.type == DecisionType.PREDICATE) {
            evaluatePredicate(node, input, det, rigor, skepticism, trustWeight, riskBudget, res);
        } else if (node.type == DecisionType.CHOICE) {
            evaluateChoice(node, input, det, empathy, chaos, focus, res);
        } else if (node.type == DecisionType.SCORE) {
            evaluateScore(node, input, det, rigor, skepticism, focus, res);
        }

        return res;
    }

    private static void evaluatePredicate(DecisionNode node, String input, MicroEmotionDetector.DetectionResult det,
                                          int rigor, int skepticism, double trustWeight, double riskBudget, DecisionResult res) {
        String stmt = (node.statement != null ? node.statement : "").toLowerCase(Locale.ROOT);
        String text = input.toLowerCase(Locale.ROOT);

        // Match tokens from statement in input with stemming and synonym expansion
        String[] stmtWords = stmt.split("\\W+");
        int matchCount = 0;
        int totalTokens = 0;
        for (String w : stmtWords) {
            if (w.length() < 3 || isStopWord(w)) continue;
            totalTokens++;
            if (matchesToken(w, text)) matchCount++;
        }
        double overlap = totalTokens > 0 ? (double) matchCount / totalTokens : 0.50;

        // Sentiment alignment bonus
        double sentimentBonus = 0.0;
        boolean stmtPositive = stmt.contains("relaxed") || stmt.contains("good") || stmt.contains("safe")
                || stmt.contains("true") || stmt.contains("pass") || stmt.contains("comfortable") || stmt.contains("happy");
        boolean stmtNegative = stmt.contains("angry") || stmt.contains("bug") || stmt.contains("error")
                || stmt.contains("fail") || stmt.contains("threat") || stmt.contains("stressed");

        if (stmtPositive && det.sentiment() > 0.1) sentimentBonus = det.sentiment() * 0.35;
        else if (stmtNegative && det.sentiment() < -0.1) sentimentBonus = Math.abs(det.sentiment()) * 0.35;
        else if (stmtPositive && det.sentiment() < -0.2) sentimentBonus = -0.30;

        double rawLikelihood = Math.max(0.02, Math.min(0.98, overlap * 0.65 + 0.20 + sentimentBonus));

        // Modulate confidence by skepticism and trust_weight
        double skepticismPenalty = (skepticism / 100.0) * 0.15;
        double trustBonus = (trustWeight - 0.50) * 0.20;
        res.confidence = Math.max(0.01, Math.min(0.99, rawLikelihood - skepticismPenalty + trustBonus));

        // Threshold to accept as boolean TRUE
        // High rigor raises acceptance threshold; high risk budget lowers threshold
        double threshold = 0.50 + ((rigor - 50) / 100.0) * 0.25 - ((riskBudget - 0.50) * 0.15);
        threshold = Math.max(0.20, Math.min(0.85, threshold));

        res.thresholdApplied = threshold;
        res.booleanDecision = res.confidence >= threshold;
        res.reasoning = String.format(Locale.ROOT,
            "Statement evaluated with %.1f%% semantic overlap and %.2f sentiment alignment. Rigor (%d) & Skepticism (%d) set threshold to %.2f.",
            overlap * 100, det.sentiment(), rigor, skepticism, threshold);
    }

    private static void evaluateChoice(DecisionNode node, String input, MicroEmotionDetector.DetectionResult det,
                                       int empathy, int chaos, double focus, DecisionResult res) {
        List<String> opts = node.options != null && !node.options.isEmpty() ? node.options : List.of("Option A", "Option B");
        String text = input.toLowerCase(Locale.ROOT);
        Map<String, Double> scores = new LinkedHashMap<>();

        String bestChoice = opts.get(0);
        double maxScore = -1.0;

        for (String opt : opts) {
            String oLower = opt.toLowerCase(Locale.ROOT);
            double score = 0.1;
            String[] tokens = oLower.split("\\W+");
            for (String t : tokens) {
                if (t.length() >= 3 && text.contains(t)) score += 0.40;
            }
            // Domain heuristics
            if ((oLower.contains("support") || oLower.contains("billing") || oLower.contains("customer")) && (text.contains("help") || text.contains("bill") || text.contains("refund"))) {
                score += 0.50;
            }
            if ((oLower.contains("bug") || oLower.contains("engineer") || oLower.contains("tech")) && (text.contains("error") || text.contains("crash") || text.contains("fail") || text.contains("stack"))) {
                score += 0.60;
            }
            if (oLower.contains("hot dog") && !oLower.contains("not") && text.contains("hot dog")) {
                score += 0.80;
            }

            // Empathy bias for human-facing / support options
            if (empathy > 70 && (oLower.contains("support") || oLower.contains("care") || oLower.contains("listen"))) {
                score += 0.15;
            }

            scores.put(opt, score);
            if (score > maxScore) {
                maxScore = score;
                bestChoice = opt;
            }
        }

        res.selectedChoice = bestChoice;
        res.choiceScores = scores;
        res.confidence = Math.min(0.98, Math.max(0.20, maxScore / (maxScore + 0.50)));
        res.reasoning = String.format(Locale.ROOT, "Choice '%s' selected with relative weight %.2f across %d options.",
            bestChoice, maxScore, opts.size());
    }

    private static void evaluateScore(DecisionNode node, String input, MicroEmotionDetector.DetectionResult det,
                                      int rigor, int skepticism, double focus, DecisionResult res) {
        String text = input.toLowerCase(Locale.ROOT);
        double min = node.minScore;
        double max = node.maxScore;

        double baseNorm = 0.50;
        // High emotional arousal or intensity scales urgency
        baseNorm += det.arousal() * 0.30;
        if (det.sentiment() < -0.3) baseNorm += Math.abs(det.sentiment()) * 0.30; // negative severity
        if (text.contains("critical") || text.contains("severe") || text.contains("blocker") || text.contains("emergency")) {
            baseNorm += 0.35;
        }
        if (text.contains("minor") || text.contains("trivial") || text.contains("cosmetic") || text.contains("low")) {
            baseNorm -= 0.30;
        }

        // Focus & rigor sharpen intensity
        baseNorm = Math.max(0.0, Math.min(1.0, baseNorm));
        double score = min + (baseNorm * (max - min));

        res.numericScore = Math.round(score * 10.0) / 10.0;
        res.normalizedScore = baseNorm;
        res.confidence = 0.85;
        res.reasoning = String.format(Locale.ROOT, "Evaluated criteria on scale [%.0f - %.0f]: Normalized intensity %.2f yields score %.1f.",
            min, max, baseNorm, res.numericScore);
    }

    /**
     * Executes a chain of decisions sequentially.
     */
    public static List<DecisionResult> executeChain(List<DecisionNode> nodes, String input, EmotionEngine emotion, Persona persona) {
        List<DecisionResult> results = new ArrayList<>();
        Map<String, DecisionResult> completed = new HashMap<>();

        for (DecisionNode node : nodes) {
            // Check condition if present
            if (node.condition != null && !node.condition.isBlank()) {
                String cond = node.condition.trim();
                boolean pass = evaluateCondition(cond, completed);
                if (!pass) {
                    DecisionResult skipped = new DecisionResult();
                    skipped.id = node.id;
                    skipped.type = node.type;
                    skipped.executed = false;
                    skipped.skippedReason = "Condition not met: " + cond;
                    results.add(skipped);
                    continue;
                }
            }

            DecisionResult r = evaluate(node, input, emotion, persona);
            results.add(r);
            completed.put(node.id, r);
        }

        return results;
    }

    private static boolean evaluateCondition(String cond, Map<String, DecisionResult> completed) {
        // Simple condition parser: "nodeId.decision == true" or "nodeId.score > 5"
        for (var e : completed.entrySet()) {
            String prefix = e.getKey() + ".";
            if (cond.startsWith(prefix)) {
                String prop = cond.substring(prefix.length());
                if (prop.contains("==")) {
                    String[] parts = prop.split("==");
                    String field = parts[0].trim();
                    String val = parts[1].trim();
                    if ("decision".equals(field)) {
                        return String.valueOf(e.getValue().booleanDecision).equalsIgnoreCase(val);
                    } else if ("selected".equals(field)) {
                        return String.valueOf(e.getValue().selectedChoice).equalsIgnoreCase(val);
                    }
                } else if (prop.contains(">")) {
                    String[] parts = prop.split(">");
                    String field = parts[0].trim();
                    double val = Double.parseDouble(parts[1].trim());
                    if ("score".equals(field)) {
                        return e.getValue().numericScore > val;
                    }
                }
            }
        }
        return true;
    }

    public static String getTemplatesJson() {
        return """
        [
          {
            "id": "predicate_cat",
            "title": "Predicate · Mochi the Cat",
            "description": "Estimate how likely it is that Mochi is feeling relaxed.",
            "type": "predicate",
            "statement": "Mochi the cat is relaxed and comfortable.",
            "default_input": "Mochi is curled up in a sunny spot, purring softly and kneading a blanket. Her ears are relaxed and her eyes are half closed."
          },
          {
            "id": "choice_support",
            "title": "Choice · Route a support request",
            "description": "Choose the team best suited to help a customer.",
            "type": "choice",
            "options": ["Billing Support", "Technical Engineering", "Account Security"],
            "default_input": "The API call fails with 401 Unauthorized after updating my billing payment method yesterday."
          },
          {
            "id": "score_triage",
            "title": "Score · Triage a bug report",
            "description": "Evaluate a bug's impact using an ordered severity scale (1-10).",
            "type": "score",
            "criteria": "Severity impact scale from 1 (trivial) to 10 (catastrophic data loss)",
            "minScore": 1.0,
            "maxScore": 10.0,
            "default_input": "The database write deadlock freezes the payment pipeline and drops customer transactions during peak traffic."
          },
          {
            "id": "choice_hotdog",
            "title": "Choice · Hot dog or not hot dog",
            "description": "Classify food based on input description.",
            "type": "choice",
            "options": ["Hot Dog", "Not Hot Dog"],
            "default_input": "A grilled frankfurter served in the slit of a partially sliced warm bun, drizzled with yellow mustard."
          },
          {
            "id": "predicate_invariant",
            "title": "Predicate · Negative Control Invariant",
            "description": "Verify if an agent claim satisfies negative control invariant.",
            "type": "predicate",
            "statement": "The implementation passes negative control validation and preserves repository invariants.",
            "default_input": "Ran python tools/verify_dream.py --latest with negative control perturbation; negative control fails as required and test suite passed."
          }
        ]
        """;
    }

    private static double getDouble(Map<?, ?> map, String key, double def) {
        if (map == null) return def;
        Object val = map.get(key);
        if (val instanceof Number n) return n.doubleValue();
        return def;
    }

    private static boolean matchesToken(String token, String text) {
        if (text.contains(token)) return true;
        if (token.length() >= 5) {
            String stem = token.substring(0, token.length() - 2);
            if (text.contains(stem)) return true;
        }
        if ("cat".equals(token) && (text.contains("feline") || text.contains("kitten") || text.contains("purr"))) return true;
        if ("relaxed".equals(token) && (text.contains("relax") || text.contains("calm") || text.contains("purr") || text.contains("content") || text.contains("peace"))) return true;
        if ("comfortable".equals(token) && (text.contains("comfort") || text.contains("cozy") || text.contains("soft") || text.contains("warm"))) return true;
        if ("safe".equals(token) && (text.contains("secur") || text.contains("protect") || text.contains("peace"))) return true;
        if ("incident".equals(token) && (text.contains("outage") || text.contains("crash") || text.contains("lockup") || text.contains("error") || text.contains("down"))) return true;
        if ("severe".equals(token) && (text.contains("critical") || text.contains("urgent") || text.contains("major") || text.contains("blocker"))) return true;
        if ("production".equals(token) && (text.contains("server") || text.contains("database") || text.contains("prod") || text.contains("checkout") || text.contains("traffic"))) return true;
        return false;
    }

    private static boolean isStopWord(String w) {
        return List.of(
            "the", "and", "is", "in", "it", "at", "on", "for", "with", "that", "this", "was", "are",
            "a", "an", "of", "to", "be", "constitutes", "constitute", "being", "as", "such", "or",
            "by", "from", "has", "have", "had", "does", "do", "did", "issue", "active"
        ).contains(w);
    }
}
