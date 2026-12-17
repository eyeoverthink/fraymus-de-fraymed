package fraymus.logic;

import fraymus.emotion.EmotionJson;
import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

public class LogicChainBridge {
    private final Path rootDir;
    private final String pyExe;

    public LogicChainBridge(Path rootDir, String pyExe) {
        this.rootDir = rootDir;
        this.pyExe = pyExe != null ? pyExe : "python";
    }

    public String runChain(String requestText) {
        try {
            Path script = rootDir.resolve("tools").resolve("run_logic_chain.py");
            ProcessBuilder pb = new ProcessBuilder(pyExe, script.toString(), requestText);
            pb.directory(rootDir.toFile());
            pb.redirectErrorStream(true);
            Process p = pb.start();
            String out = new String(p.getInputStream().readAllBytes(), StandardCharsets.UTF_8).trim();
            p.waitFor(120, java.util.concurrent.TimeUnit.SECONDS);
            if (out.startsWith("{") && out.endsWith("}")) {
                return out;
            }
            return "{\"error\":\"logic chain failed\",\"raw\":\"" + EmotionJson.esc(out) + "\"}";
        } catch (Exception e) {
            return "{\"error\":\"" + EmotionJson.esc(e.getMessage()) + "\"}";
        }
    }

    public String listRuns() {
        try {
            Path runsDir = rootDir.resolve("tools").resolve("logic_chain").resolve("runs");
            if (!Files.exists(runsDir)) return "[]";
            List<String> list = new ArrayList<>();
            try (var s = Files.list(runsDir)) {
                s.filter(p -> p.toString().endsWith(".json")).sorted((a, b) -> {
                    try { return Files.getLastModifiedTime(b).compareTo(Files.getLastModifiedTime(a)); }
                    catch (Exception e) { return 0; }
                }).limit(20).forEach(p -> {
                    try {
                        String raw = Files.readString(p, StandardCharsets.UTF_8);
                        Object o = EmotionJson.parse(raw);
                        if (o instanceof Map<?, ?> m) {
                            String id = (String) m.get("id");
                            String req = (String) m.get("request");
                            String status = (String) m.get("status");
                            String created = (String) m.get("created_at");
                            list.add(String.format("{\"id\":\"%s\",\"request\":\"%s\",\"status\":\"%s\",\"created_at\":\"%s\"}",
                                EmotionJson.esc(id), EmotionJson.esc(req), EmotionJson.esc(status), EmotionJson.esc(created)));
                        }
                    } catch (Exception ignored) {}
                });
            }
            return "[" + String.join(",", list) + "]";
        } catch (Exception e) {
            return "[]";
        }
    }
}
