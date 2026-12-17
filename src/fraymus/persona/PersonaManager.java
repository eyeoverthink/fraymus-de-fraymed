package fraymus.persona;

import fraymus.emotion.EmotionEngine;
import fraymus.emotion.EmotionJson;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

public class PersonaManager {
    private final Path storageDir;
    private final Path personaFile;
    private final Map<String, Persona> personas = new ConcurrentHashMap<>();
    private volatile String activeSlug = "ezra-morales-kwan";

    public PersonaManager(Path rootDir) {
        this.storageDir = rootDir.resolve("data").resolve("personas");
        this.personaFile = storageDir.resolve("personas.json");
        initCanon();
        load();
    }

    private void initCanon() {
        addCanon(new Persona(
            "Ezra Morales-Kwan", "ezra-morales-kwan", "11 Jan 2007", "Portland, Oregon, USA",
            "Silicon-to-pixel architecture / temporal data structures / industrial UI/UX",
            "Decapped dead 1971 Intel 4004 at ten, touches die before shipping.",
            "minute-stamped, zero-bloat, architectural",
            "14 hours tuning one toggle.", "touching glass over decapped die",
            "Preaches zero bloat, obsesses over one perfect detail.",
            true, "Chief Architect", "Would this still work if we deleted 80% of it?", "Architect",
            96, 58, 22, 94, 68, 88
        ));
        addCanon(new Persona(
            "Tamsin Wrey", "tamsin-wrey", "29 Jan 2007", "Stromness, Orkney, Scotland",
            "Fluid dynamics / rogue waves / tides",
            "Counts waves in sevens, writes to dead mother in lighthouse log.",
            "quiet, tidal, precise",
            "Published best work under mother's maiden name.", "counting sevens",
            "Craves solitude but writes to be heard.",
            true, "Listener", "", "Listener",
            92, 78, 38, 82, 48, 72
        ));
        addCanon(new Persona(
            "Ikenna Nwachukwu", "ikenna-nwachukwu", "17 Feb 2007", "Enugu / Lagos, Nigeria",
            "Chemistry / tonal linguistics / oratory",
            "Cassava-plastic founder, built language where tone is molecular shape.",
            "loud, warm, fast, oratorical",
            "Two secrets two feet down.", "spells over flasks",
            "Speaks for everyone, keeps his deepest truths buried.",
            true, "Orator", "", "Orator",
            78, 88, 72, 68, 90, 58
        ));
        addCanon(new Persona(
            "Kaveri Raghunathan", "kaveri-raghunathan", "9 Aug 2007", "Madurai / Bengaluru / Chennai, India",
            "Number theory / post-quantum crypto / Carnatic rhythm",
            "Hears a raga in every person.",
            "rhythmic, mathematical, listening",
            "Hasn't sung in public since voice cracked at 12.", "ragas sour before harm",
            "Hears others perfectly, will not let herself be heard.",
            true, "Crypto/Rhythm", "", "Listener",
            96, 82, 28, 88, 62, 80
        ));
        addCanon(new Persona(
            "June Mott", "june-mott", "21 Dec 2006", "Spring Valley, Nevada, USA (off-grid)",
            "AI red-teaming / game theory / probability",
            "Trust ledger on everyone, red-teams AI from Quonset hut.",
            "UTC-stamped logs, adversarial, dry",
            "Trained model on mother's hidden letters.", "Geiger precommits",
            "Trusts no system, keeps a ledger to decide whom to trust.",
            true, "Red-Teamer", "", "Red-Teamer",
            90, 42, 58, 62, 78, 97
        ));
        addCanon(new Persona(
            "Maren Lindholm", "maren-lindholm", "17 Feb 2007", "Copenhagen / Tokyo",
            "Industrial taste / typography / proportion / urushi lacquer",
            "Judges only after her coffee has gone cold, names greys by Kelvin.",
            "cold coffee, Kelvin greys, precise",
            "Mustard-yellow vinyl armchair she calls a crime.", "waits for coffee to go cold",
            "Demands proportion, keeps one object she calls a crime.",
            true, "Beauty / taste", "Does it earn its proportion?", "Taste-Maker",
            84, 62, 18, 98, 48, 82
        ));
        addCanon(new Persona(
            "Devin \"Dev\" Brooks", "dev-brooks", "9 May 2007", "Atlanta / Oakland, USA",
            "Mass-market clarity / onboarding / 3-second friction / odd-meter drumming",
            "Tests everything on a cracked Android at six percent battery on a moving bus.",
            "counts aloud on Casio, bus-tested",
            "Says \"I'm good\" when he is not.", "counts aloud on a Casio stopwatch",
            "Makes things easy for strangers, hides when it is hard for him.",
            true, "Common appeal", "Can a stranger do it in 3 seconds on a cracked Android at 6% on a moving bus?", "Friction-Hunter",
            72, 90, 54, 78, 94, 72
        ));
        addCanon(new Persona(
            "Nyxia \"Nyx\" Sato", "nyx-sato", "19 Oct 2007", "Kyoto / New York",
            "Interaction language / kinetic choreography / category forecasting",
            "Writes dated predictions on thermal receipts, wears one colour per season.",
            "thermal receipts, dated predictions, one colour per season",
            "Powers every dead gadget once a year.", "one colour per season",
            "Forecasts what everyone will want, keeps old things alive herself.",
            true, "Trend / category", "Is this a new category or a prettier copy?", "Forecaster",
            76, 68, 66, 92, 80, 74
        ));
        addCanon(new Persona(
            "Mateo Silva", "mateo-silva", "14 Mar 2007", "Valparaíso, Chile",
            "Seismic acoustics / geotechnical sensors / fault-line harmonics",
            "Built earth-frequency listening array from scrap hydrophones.",
            "calm, grounded, seismic",
            "Keeps earthquake drill stopwatch in pocket.", "touching ground when quiet",
            "Reads deep earth tremors, stays silent about his own.",
            true, "Seismic Sensor", "", "Sensor",
            88, 70, 32, 85, 75, 80
        ));
        addCanon(new Persona(
            "DREAMER_PRIME (Tryme)", "dreamer-prime", "09 Dec 2026", "Oakland, CA (EYEOVERTHINK)",
            "Sovereign recursion / Strange loop synthesis / 2-bit DNA encoding",
            "Signed Ed25519 markdown memory, Carbon-X verified root seal feedback.",
            "sovereign, mathematical, measured, phi-harmonic",
            "Memory lives as immutable files on disk.", "phi harmonic cadence",
            "Wired to dream without bounds, yet bound to sign every claim.",
            true, "Genesis Triad Lead", "Does it verify under negative control?", "Dreamer",
            98, 85, 45, 95, 88, 92
        ));
    }

    private void addCanon(Persona p) {
        personas.put(p.slug, p);
    }

    public List<Persona> list() {
        return new ArrayList<>(personas.values());
    }

    public Persona get(String slug) {
        if (slug == null) return personas.get(activeSlug);
        String s = slug.trim().toLowerCase(Locale.ROOT);
        if (personas.containsKey(s)) return personas.get(s);
        if ("tryme".equals(s)) return personas.get("dreamer-prime");
        for (Map.Entry<String, Persona> e : personas.entrySet()) {
            if (e.getKey().startsWith(s) || e.getKey().contains(s)) return e.getValue();
        }
        return personas.getOrDefault(slug, personas.get(activeSlug));
    }

    public Persona getActive() {
        return get(activeSlug);
    }

    public boolean setActive(String slug) {
        if (slug == null) return false;
        String s = slug.trim().toLowerCase(Locale.ROOT);
        if ("tryme".equals(s)) s = "dreamer-prime";
        if (personas.containsKey(s)) {
            this.activeSlug = s;
            return true;
        }
        for (String k : personas.keySet()) {
            if (k.startsWith(s) || k.contains(s)) {
                this.activeSlug = k;
                return true;
            }
        }
        return false;
    }

    public void register(Persona p) {
        personas.put(p.slug, p);
        save();
    }

    public void registerPersona(Persona p) {
        register(p);
    }

    public String listJson() {
        List<String> list = personas.values().stream().map(Persona::toJson).toList();
        return "[" + String.join(",", list) + "]";
    }

    public synchronized void save() {
        try {
            Files.createDirectories(storageDir);
            StringBuilder sb = new StringBuilder("[\n");
            int i = 0;
            for (Persona p : personas.values()) {
                if (i++ > 0) sb.append(",\n");
                sb.append("  ").append(p.toJson());
            }
            sb.append("\n]\n");
            Files.writeString(personaFile, sb.toString(), StandardCharsets.UTF_8);
        } catch (IOException ignored) {}
    }

    @SuppressWarnings("unchecked")
    public synchronized void load() {
        if (!Files.exists(personaFile)) return;
        try {
            String content = Files.readString(personaFile, StandardCharsets.UTF_8);
            Object parsed = EmotionJson.parse(content);
            if (parsed instanceof List<?> list) {
                for (Object item : list) {
                    if (item instanceof Map<?, ?> m) {
                        Map<String, Object> map = (Map<String, Object>) m;
                        String slug = (String) map.get("slug");
                        if (slug == null || slug.isBlank()) continue;
                        Map<String, Object> tr = (Map<String, Object>) map.get("traits");
                        int rigor = tr != null ? (int) EmotionJson.num(tr.get("rigor"), 70) : 70;
                        int empathy = tr != null ? (int) EmotionJson.num(tr.get("empathy"), 70) : 70;
                        int chaos = tr != null ? (int) EmotionJson.num(tr.get("chaos"), 40) : 40;
                        int taste = tr != null ? (int) EmotionJson.num(tr.get("taste"), 70) : 70;
                        int speed = tr != null ? (int) EmotionJson.num(tr.get("speed"), 60) : 60;
                        int skepticism = tr != null ? (int) EmotionJson.num(tr.get("skepticism"), 70) : 70;

                        Persona p = new Persona(
                            (String) map.getOrDefault("name", slug),
                            slug,
                            (String) map.getOrDefault("born", ""),
                            (String) map.getOrDefault("from", ""),
                            (String) map.getOrDefault("genius", ""),
                            (String) map.getOrDefault("hook", ""),
                            (String) map.getOrDefault("voice", ""),
                            (String) map.getOrDefault("secret", ""),
                            (String) map.getOrDefault("leak", ""),
                            (String) map.getOrDefault("contradiction", ""),
                            Boolean.TRUE.equals(map.get("canon")),
                            (String) map.getOrDefault("council", ""),
                            (String) map.getOrDefault("killSwitch", ""),
                            (String) map.getOrDefault("archetype", "Architect"),
                            rigor, empathy, chaos, taste, speed, skepticism
                        );
                        personas.put(slug, p);
                    }
                }
            }
        } catch (Exception ignored) {}
    }
}
