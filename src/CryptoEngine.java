import java.nio.file.Path;

/**
 * Backward compatibility alias for fraymus.crypto.CryptoEngine.
 */
public class CryptoEngine extends fraymus.crypto.CryptoEngine {
    public CryptoEngine(Path root) {
        super(root);
    }
}