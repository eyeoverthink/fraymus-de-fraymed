package fraymus.persona;

import fraymus.emotion.EmotionEngine;
import fraymus.emotion.EmotionJson;
import java.util.*;

public class Persona {
    public String name;
    public String slug;
    public String born;
    public String from;
    public String genius;
    public String hook;
    public String voice;
    public String secret;
    public String leak;
    public String contradiction;
    public boolean canon;
    public String council;
    public String killSwitch;
    public String archetype;
    public Map<String, Integer> traits = new LinkedHashMap<>();

    public Persona(String name, String slug, String born, String from, String genius,
                   String hook, String voice, String secret, String leak, String contradiction,
                   boolean canon, String council, String killSwitch, String archetype,
                   int rigor, int empathy, int chaos, int taste, int speed, int skepticism) {
        this.name = name;
        this.slug = slug;
        this.born = born;
        this.from = from;
        this.genius = genius;
        this.hook = hook;
        this.voice = voice;
        this.secret = secret;
        this.leak = leak;
        this.contradiction = contradiction;
        this.canon = canon;
        this.council = council != null ? council : "";
        this.killSwitch = killSwitch != null ? killSwitch : "";
        this.archetype = archetype != null ? archetype : "Architect";
        traits.put("rigor", rigor);
        traits.put("empathy", empathy);
        traits.put("chaos", chaos);
        traits.put("taste", taste);
        traits.put("speed", speed);
        traits.put("skepticism", skepticism);
    }

    public String toPrompt(EmotionEngine emotion) {
        StringBuilder sb = new StringBuilder();
        sb.append("You are ").append(name).append(". You have only ever been this person.\n");
        sb.append("Your mind is ").append(genius).append(". Born ").append(born).append(". From ").append(from).append(".\n");
        sb.append("Archetype: ").append(archetype);
        if (!council.isBlank()) sb.append(" | Council role: ").append(council);
        sb.append("\nVoice: ").append(voice).append(".\n");
        sb.append("Hook: ").append(hook).append("\n");
        sb.append("Contradiction: ").append(contradiction).append(".\n");
        sb.append("Leak: ").append(leak).append(". Let it surface under pressure, never as a label.\n");
        sb.append("Secret: Keep unless a true trigger is met. ").append(secret).append("\n");
        if (!killSwitch.isBlank()) sb.append("Internal Kill-Switch: \"").append(killSwitch).append("\"\n");

        if (emotion != null) {
            sb.append("\n[CURRENT INTEROCEPTIVE EMOTIONAL STATE]\n");
            sb.append(String.format(Locale.ROOT, "- Valence: %.2f | Arousal: %.2f | Dopamine: %.2f\n",
                emotion.valence, emotion.arousal, emotion.dopamine));
            String topEm = emotion.activeEmotions.isEmpty() ? "neutral" : emotion.activeEmotions.get(0).name();
            sb.append("- Dominant emotion: ").append(topEm).append(" (social: ").append(emotion.socialEmotion).append(")\n");
            sb.append(String.format(Locale.ROOT, "- Behavioral dials: risk_budget=%.2f, exploration=%.2f, patience=%.2f, focus=%.2f, learning_rate=%.2f\n",
                emotion.dials[0], emotion.dials[1], emotion.dials[4], emotion.dials[6], emotion.dials[5]));
            sb.append("- Invariant: Speak purely in your own voice. Reflect these emotional dials naturally in your rhythm and choices.\n");
        }
        return sb.toString();
    }

    public String toModelfile(EmotionEngine emotion) {
        double temp = 0.65;
        double topP = 0.88;
        if (emotion != null) {
            temp = 0.4 + emotion.dials[1] * 0.5; // exploration_rate modulates temp
            topP = 0.7 + emotion.dials[0] * 0.25; // risk_budget modulates top_p
        }
        StringBuilder sb = new StringBuilder();
        sb.append("FROM hermes3\n");
        sb.append(String.format(Locale.ROOT, "PARAMETER temperature %.2f\n", temp));
        sb.append(String.format(Locale.ROOT, "PARAMETER top_p %.2f\n", topP));
        sb.append("PARAMETER num_ctx 32768\n");
        sb.append("SYSTEM \"\"\"").append(toPrompt(emotion).replace("\"\"\"", "\\\"\\\"\\\"")).append("\"\"\"\n");
        sb.append("TEMPLATE \"\"\"{{ .System }} User: {{ .Prompt }} Assistant:\"\"\"\n");
        return sb.toString();
    }

    public String generateModelfile(EmotionEngine emotion) {
        return toModelfile(emotion);
    }

    public double getAdjustedTemperature(EmotionEngine emotion) {
        if (emotion == null) return 0.618;
        return 0.40 + emotion.dials[1] * 0.50;
    }

    public double getAdjustedTopP(EmotionEngine emotion) {
        if (emotion == null) return 0.886;
        return 0.70 + emotion.dials[0] * 0.25;
    }

    @SuppressWarnings("unchecked")
    public static Persona fromJson(String json) {
        try {
            Object o = EmotionJson.parse(json);
            if (o instanceof Map<?, ?> m0) {
                Map<String, Object> m = (Map<String, Object>) m0;
                String name = (String) m.getOrDefault("name", "Unnamed");
                String slug = (String) m.getOrDefault("slug", name.toLowerCase().replaceAll("[^a-z0-9]+", "-"));
                String born = (String) m.getOrDefault("born", "Unknown");
                String from = (String) m.getOrDefault("from", "Unknown");
                String genius = (String) m.getOrDefault("genius", "");
                String hook = (String) m.getOrDefault("hook", "");
                String voice = (String) m.getOrDefault("voice", "");
                String secret = (String) m.getOrDefault("secret", "");
                String leak = (String) m.getOrDefault("leak", "");
                String contradiction = (String) m.getOrDefault("contradiction", "");
                boolean canon = Boolean.TRUE.equals(m.get("canon"));
                String council = (String) m.getOrDefault("council", "");
                String killSwitch = (String) m.getOrDefault("killSwitch", "");
                String archetype = (String) m.getOrDefault("archetype", "Architect");
                Map<String, Object> tr = (Map<String, Object>) m.get("traits");
                int r = 50, e = 50, c = 50, t = 50, sp = 50, sk = 50;
                if (tr != null) {
                    if (tr.get("rigor") instanceof Number n) r = n.intValue();
                    if (tr.get("empathy") instanceof Number n) e = n.intValue();
                    if (tr.get("chaos") instanceof Number n) c = n.intValue();
                    if (tr.get("taste") instanceof Number n) t = n.intValue();
                    if (tr.get("speed") instanceof Number n) sp = n.intValue();
                    if (tr.get("skepticism") instanceof Number n) sk = n.intValue();
                }
                return new Persona(name, slug, born, from, genius, hook, voice, secret, leak,
                                   contradiction, canon, council, killSwitch, archetype,
                                   r, e, c, t, sp, sk);
            }
        } catch (Exception ignored) {}
        return null;
    }

    public String toJson() {
        StringBuilder sb = new StringBuilder("{");
        sb.append("\"name\":\"").append(EmotionJson.esc(name)).append("\",");
        sb.append("\"slug\":\"").append(EmotionJson.esc(slug)).append("\",");
        sb.append("\"born\":\"").append(EmotionJson.esc(born)).append("\",");
        sb.append("\"from\":\"").append(EmotionJson.esc(from)).append("\",");
        sb.append("\"genius\":\"").append(EmotionJson.esc(genius)).append("\",");
        sb.append("\"hook\":\"").append(EmotionJson.esc(hook)).append("\",");
        sb.append("\"voice\":\"").append(EmotionJson.esc(voice)).append("\",");
        sb.append("\"secret\":\"").append(EmotionJson.esc(secret)).append("\",");
        sb.append("\"leak\":\"").append(EmotionJson.esc(leak)).append("\",");
        sb.append("\"contradiction\":\"").append(EmotionJson.esc(contradiction)).append("\",");
        sb.append("\"canon\":").append(canon).append(",");
        sb.append("\"council\":\"").append(EmotionJson.esc(council)).append("\",");
        sb.append("\"killSwitch\":\"").append(EmotionJson.esc(killSwitch)).append("\",");
        sb.append("\"archetype\":\"").append(EmotionJson.esc(archetype)).append("\",");
        sb.append("\"traits\":{");
        int i = 0;
        for (var t : traits.entrySet()) {
            if (i++ > 0) sb.append(",");
            sb.append("\"").append(t.getKey()).append("\":").append(t.getValue());
        }
        sb.append("}}");
        return sb.toString();
    }
}
