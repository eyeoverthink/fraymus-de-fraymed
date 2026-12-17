package fraymus.knowledge;

import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.MessageDigest;
import java.time.Instant;

public class AkashicRecord {
    private final Path rootDir;
    private final Path ledgerFile;

    public AkashicRecord(Path rootDir) {
        this.rootDir = rootDir;
        this.ledgerFile = rootDir.resolve("CognitiveEventLedger.jsonl");
    }

    public String addBlock(String kind, String body) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] dig = md.digest((kind + ":" + body).getBytes(StandardCharsets.UTF_8));
            StringBuilder hex = new StringBuilder();
            for (int i = 0; i < 8; i++) hex.append(String.format("%02x", dig[i]));
            String sha = hex.toString();
            String entry = String.format("{\"ts\":\"%s\",\"type\":\"AKASHIC_%s\",\"sha\":\"%s\",\"detail\":\"%s\"}\n",
                Instant.now(), kind, sha, body.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n").replace("\r", "\\r"));
            Files.writeString(ledgerFile, entry, StandardCharsets.UTF_8, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
            return sha;
        } catch (Exception e) {
            return "err-" + System.currentTimeMillis();
        }
    }
}
