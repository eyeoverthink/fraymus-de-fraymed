import java.nio.file.*;

public class PlasmidTest {
    public static void main(String[] args) throws Exception {
        Path root = Paths.get(args.length > 0 ? args[0] : ".");
        // bypass constructor (it spawns listener + git); test the static DNA engine + a minimal instance path
        String probe = "FRAYPLASMID offline probe";
        String strand = FraymusDreamer120BDaemon.encodeTo2BitDNA(probe.getBytes());
        String back = new String(FraymusDreamer120BDaemon.decodeFrom2BitDNA(strand));
        System.out.println("roundtrip=" + probe.equals(back));

        FraymusDreamer120BDaemon d = new FraymusDreamer120BDaemon(root);
        System.out.println(d.writePlasmid("OFFLINE_PLASMID_TEST"));
        // delete a tracked artifact copy? No — non-destructive: recover with nothing missing
        System.out.println(d.plasmidRecover(false));
        // force restore proves write path
        System.out.println(d.plasmidRecover(true));
        System.exit(0);
    }
}
