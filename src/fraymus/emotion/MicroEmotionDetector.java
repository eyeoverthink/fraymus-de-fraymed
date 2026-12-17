package fraymus.emotion;

import java.util.*;

/**
 * MicroEmotionDetector: Zero-dependency text micro-emotional detection engine.
 * Extracted and ported from Obsidian Micro Emotional Detection.
 * Computes valence (sentiment), arousal, primary and secondary emotion,
 * normalized distribution, and word matches.
 */
public class MicroEmotionDetector {

    public record EmotionMatch(String word, String emotion, boolean negated) {
        public String toJson() {
            return String.format(Locale.ROOT, "{\"word\":\"%s\",\"emotion\":\"%s\",\"negated\":%b}",
                EmotionJson.esc(word), EmotionJson.esc(emotion), negated);
        }
    }

    public record DetectionResult(
        String primary,
        String secondary,
        double intensity,
        double sentiment, // valence [-1, 1]
        double arousal,   // [0, 1]
        Map<String, Double> scores,
        Map<String, Double> normalized,
        List<EmotionMatch> matches
    ) {
        public String toJson() {
            StringBuilder sb = new StringBuilder("{");
            sb.append("\"primary\":\"").append(EmotionJson.esc(primary)).append("\",");
            sb.append("\"secondary\":\"").append(EmotionJson.esc(secondary)).append("\",");
            sb.append(String.format(Locale.ROOT, "\"intensity\":%.4f,", intensity));
            sb.append(String.format(Locale.ROOT, "\"sentiment\":%.4f,", sentiment));
            sb.append(String.format(Locale.ROOT, "\"arousal\":%.4f,", arousal));
            sb.append("\"scores\":{");
            int i = 0;
            for (var e : scores.entrySet()) {
                if (i++ > 0) sb.append(",");
                sb.append("\"").append(e.getKey()).append("\":").append(String.format(Locale.ROOT, "%.4f", e.getValue()));
            }
            sb.append("},\"normalized\":{");
            i = 0;
            for (var e : normalized.entrySet()) {
                if (i++ > 0) sb.append(",");
                sb.append("\"").append(e.getKey()).append("\":").append(String.format(Locale.ROOT, "%.4f", e.getValue()));
            }
            sb.append("},\"matches\":[");
            for (int j = 0; j < matches.size(); j++) {
                if (j > 0) sb.append(",");
                sb.append(matches.get(j).toJson());
            }
            sb.append("]}");
            return sb.toString();
        }
    }

    private static final Map<String, List<String>> FE = new HashMap<>();
    private static final Set<String> INTENSIFIERS = new HashSet<>(Arrays.asList(
        "very", "so", "really", "extremely", "super", "absolutely", "totally",
        "quite", "incredibly", "deeply", "utterly", "highly", "soo", "such"
    ));
    private static final Set<String> NEGATORS = new HashSet<>(Arrays.asList(
        "not", "no", "never", "nothing", "nowhere", "none", "nobody", "hardly", "scarcely", "neither", "nor"
    ));
    private static final Map<String, String> OPPOSITES = Map.of(
        "joy", "sadness",
        "sadness", "joy",
        "anger", "love",
        "fear", "joy",
        "surprise", "fear",
        "love", "sadness",
        "anxiety", "joy"
    );
    private static final List<String> SARCASM = Arrays.asList(
        "yeah right", "sure thing", "just great", "just wonderful", "oh wonderful",
        "as if", "nice try", "great job", "big surprise", "sure jan", "yeah sure"
    );

    private static final Map<String, List<String>> WORD_INDEX = new HashMap<>();

    static {
        FE.put("joy", Arrays.asList(
            "happy", "happiness", "joyful", "joy", "excited", "excitement", "grateful", "gratitude",
            "cheerful", "delighted", "delight", "optimistic", "optimism", "elated", "content", "contentment",
            "ecstatic", "glad", "upbeat", "vibrant", "blessed", "thrilled", "thrill", "wonderful", "fantastic",
            "amazing", "awesome", "lovely", "beautiful", "bright", "sunny", "radiant", "energetic", "playful",
            "giggly", "laughing", "laugh", "smile", "smiling", "euphoric", "euphoria", "lucky", "fortunate",
            "proud", "pride", "satisfied", "satisfaction", "hopeful", "hope", "light", "alive", "free", "fun", "funny", "haha", "hehe",
            "breakthrough", "harmony", "harmonious", "achieve", "achieved", "triumph", "victory", "magnificent"
        ));
        FE.put("sadness", Arrays.asList(
            "sad", "sadness", "lonely", "loneliness", "empty", "emptiness", "tired", "exhausted", "exhaustion",
            "grief", "grieving", "depressed", "depression", "hopeless", "hopelessness", "disappointed", "disappointment",
            "heartbroken", "heartbreak", "gloomy", "gloom", "dejected", "miserable", "misery", "tearful", "tears",
            "crying", "cry", "weary", "drained", "defeated", "devastated", "devastation", "blue", "down", "low",
            "heavy", "hollow", "numb", "worthless", "worthlessness", "despair", "despairing", "sorrow", "sorrowful",
            "somber", "melancholy", "mourning", "lost", "alone", "isolated", "isolation", "hurt", "hurting"
        ));
        FE.put("anger", Arrays.asList(
            "angry", "anger", "frustrated", "frustration", "annoyed", "annoyance", "betrayed", "betrayal",
            "furious", "fury", "irritated", "irritation", "mad", "enraged", "rage", "resentful", "resentment",
            "bitter", "bitterness", "hostile", "hostility", "aggravated", "aggravation", "indignant", "indignation",
            "outraged", "outrage", "livid", "seething", "pissed", "offended", "offense", "hate", "hatred",
            "despise", "contempt", "disgusted", "disgust", "jealous", "jealousy", "grudging", "spite", "vindictive", "wrath", "spiteful"
        ));
        FE.put("fear", Arrays.asList(
            "afraid", "fear", "fearful", "scared", "terrified", "terror", "nervous", "worried", "worry",
            "overwhelmed", "overwhelm", "insecure", "insecurity", "dread", "panic", "panicked", "frightened",
            "fright", "apprehensive", "apprehension", "uneasy", "horrified", "horror", "trembling", "shaky",
            "vulnerable", "helpless", "helplessness", "threatened", "threat", "doubt", "doubtful", "uncertain",
            "uncertainty", "alarming", "alarm", "risk", "risky", "unsafe", "paranoid"
        ));
        FE.put("surprise", Arrays.asList(
            "surprised", "surprise", "shocked", "shock", "amazed", "amazement", "astonished", "astonishment",
            "wow", "unexpected", "unbelievable", "stunning", "stunned", "bewildered", "bewilderment", "awe",
            "awestruck", "speechless", "mindblown", "incredible", "whoa", "omg", "wtf", "curious", "curiosity",
            "startled", "startling", "abrupt", "sudden", "odd", "strange", "weird", "bizarre", "unforeseen", "astonishing"
        ));
        FE.put("love", Arrays.asList(
            "love", "loving", "affection", "affectionate", "caring", "adored", "adoration", "compassion",
            "compassionate", "fondness", "fond", "warmth", "warm", "beloved", "cherish", "cherished",
            "tenderness", "tender", "intimate", "intimacy", "devoted", "devotion", "kindness", "kind",
            "gentle", "gentleness", "heartfelt", "heartwarming", "sweet", "sweetness", "adore", "admired",
            "admiration", "connection", "connected", "closeness", "close", "hugging", "cuddle", "cuddly",
            "romantic", "romance", "passionate", "passion", "infatuated", "infatuation", "crush", "loved"
        ));
        FE.put("anxiety", Arrays.asList(
            "anxious", "anxiety", "overthinking", "stressed", "stress", "restless", "uneasy", "tense", "tension",
            "nervousness", "worrying", "pressure", "pressured", "spiraling", "spiral", "racing", "jittery",
            "jitters", "onedge", "overworked", "burnt", "burnout", "unsettled", "intrusive", "rumination",
            "ruminating", "catastrophic", "catastrophizing", "sweating", "heartbeat", "palpitations", "insomnia",
            "sleepless", "fidgety", "edgy", "wound", "tight", "suffocating", "choking", "dizzy", "nauseous",
            "panic", "panicking", "frazzled", "wired"
        ));

        for (var entry : FE.entrySet()) {
            for (String w : entry.getValue()) {
                WORD_INDEX.computeIfAbsent(w.toLowerCase(), k -> new ArrayList<>()).add(entry.getKey());
            }
        }
    }

    public static DetectionResult detect(String text) {
        if (text == null || text.isBlank()) {
            Map<String, Double> zero = new LinkedHashMap<>();
            for (String e : Arrays.asList("joy", "sadness", "anger", "fear", "surprise", "love", "anxiety")) zero.put(e, 0.0);
            return new DetectionResult("neutral", "neutral", 0.0, 0.0, 0.1, zero, zero, Collections.emptyList());
        }

        String[] rawTokens = text.split("\\s+");
        List<String> tokens = new ArrayList<>();
        for (String raw : rawTokens) {
            String clean = raw.toLowerCase().replaceAll("[^\\p{L}\\p{N}']", "").replaceAll("^'+|'+$", "");
            if (!clean.isEmpty()) tokens.add(clean);
        }

        Map<String, Double> scores = new LinkedHashMap<>();
        for (String e : Arrays.asList("joy", "sadness", "anger", "fear", "surprise", "love", "anxiety")) {
            scores.put(e, 0.0);
        }

        List<EmotionMatch> matches = new ArrayList<>();
        int posCount = 0;
        int negCount = 0;
        double capsBonus = 0.0;
        int exclamations = 0;
        for (char c : text.toCharArray()) if (c == '!') exclamations++;
        double boost = exclamations >= 1 ? Math.min(0.6, exclamations * 0.15) : 0.0;
        if (text.contains("!!!")) boost += 0.3;

        for (int i = 0; i < tokens.size(); i++) {
            String t = tokens.get(i);
            String raw = i < rawTokens.length ? rawTokens[i] : t;
            String lettersOnly = raw.replaceAll("[^A-Za-z]", "");
            double factor = 1.0;
            if (lettersOnly.length() >= 3 && lettersOnly.equals(lettersOnly.toUpperCase())) {
                factor *= 1.5;
                capsBonus += 0.1;
            }
            if (i > 0 && INTENSIFIERS.contains(tokens.get(i - 1))) factor *= 1.6;
            if (i > 1 && INTENSIFIERS.contains(tokens.get(i - 2))) factor *= 1.2;

            boolean isNeg = (i > 0 && (NEGATORS.contains(tokens.get(i - 1)) || tokens.get(i - 1).contains("n't")))
                         || (i > 1 && NEGATORS.contains(tokens.get(i - 2)));

            List<String> ems = WORD_INDEX.get(t);
            if (ems != null) {
                for (String em : ems) {
                    if (isNeg) {
                        scores.put(em, Math.max(0, scores.get(em) - factor * 0.8));
                        String opp = OPPOSITES.getOrDefault(em, "neutral");
                        if (!opp.equals("neutral")) {
                            scores.put(opp, scores.get(opp) + factor * 0.4);
                            matches.add(new EmotionMatch(raw, opp, true));
                        }
                    } else {
                        scores.put(em, scores.get(em) + factor);
                        matches.add(new EmotionMatch(raw, em, false));
                    }
                }
            }

            if (FE.get("joy").contains(t) || FE.get("love").contains(t) || t.equals("good") || t.equals("great") || t.equals("fine")) {
                posCount++;
            }
            if (FE.get("sadness").contains(t) || FE.get("anger").contains(t) || FE.get("fear").contains(t) || FE.get("anxiety").contains(t)) {
                negCount++;
            }
        }

        String lower = text.toLowerCase();
        for (String s : SARCASM) {
            if (lower.contains(s)) {
                scores.put("surprise", scores.get("surprise") + 1.5);
                scores.put("joy", Math.max(0, scores.get("joy") - 0.8));
                scores.put("love", Math.max(0, scores.get("love") - 0.5));
                break;
            }
        }

        if (boost > 0) {
            for (String k : scores.keySet()) {
                if (scores.get(k) > 0) scores.put(k, scores.get(k) * (1.0 + boost));
            }
        }

        double total = 0.0;
        for (double v : scores.values()) total += v;

        Map<String, Double> normalized = new LinkedHashMap<>();
        String primary = "neutral";
        String secondary = "neutral";
        double primaryIntensity = 0.0;
        double sentiment;
        double arousal;

        if (total == 0.0) {
            for (String k : scores.keySet()) normalized.put(k, 1.0 / scores.size());
            primary = "neutral";
            secondary = "neutral";
            primaryIntensity = 0.15;
            sentiment = (posCount - negCount) / (double) Math.max(1, posCount + negCount);
            arousal = Math.min(1.0, (boost + capsBonus) / 2.0 + 0.1);
        } else {
            for (String k : scores.keySet()) normalized.put(k, scores.get(k) / total);
            List<Map.Entry<String, Double>> sorted = new ArrayList<>(normalized.entrySet());
            sorted.sort((a, b) -> Double.compare(b.getValue(), a.getValue()));
            primary = sorted.get(0).getKey();
            primaryIntensity = sorted.get(0).getValue();
            if (sorted.size() > 1 && sorted.get(1).getValue() > 0.05) {
                secondary = sorted.get(1).getKey();
            }
            double wordBal = (posCount - negCount) / (double) Math.max(1, posCount + negCount);
            double emShift = switch (primary) {
                case "joy" -> 0.5;
                case "love" -> 0.4;
                case "surprise" -> 0.1;
                case "sadness" -> -0.4;
                case "anger" -> -0.5;
                case "fear" -> -0.3;
                case "anxiety" -> -0.4;
                default -> 0.0;
            };
            sentiment = Math.max(-1.0, Math.min(1.0, wordBal + emShift * primaryIntensity));
            arousal = Math.min(1.0, total / (tokens.size() * 0.7 + 2.0) + boost * 0.4 + capsBonus * 0.2 + Math.abs(sentiment) * 0.2);
            if (arousal < 0.15) arousal = 0.15;
        }

        return new DetectionResult(primary, secondary, primaryIntensity, sentiment, arousal, scores, normalized, matches);
    }
}
