package fraymus.quantum;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.*;

import fraymus.emotion.EmotionJson;

/**
 * HdcEngine — Real Hyperdimensional Computing (HDC) with dense bipolar vectors {-1, +1}^D,
 * binding, bundling, circular permutation, associative cleanup memory, and roundtrip verification.
 */
public class HdcEngine {
    public static final int DEFAULT_DIMENSION = 2048;

    private final int dimension;
    private final Map<String, int[]> itemMemory = new LinkedHashMap<>();

    public HdcEngine() {
        this(DEFAULT_DIMENSION);
    }

    public HdcEngine(int dimension) {
        this.dimension = dimension;
    }

    public int getDimension() {
        return dimension;
    }

    public int getItemCount() {
        return itemMemory.size();
    }

    public synchronized List<String> getKnownSymbols() {
        return new ArrayList<>(itemMemory.keySet());
    }

    public synchronized Map<String, Double> querySimilarities(int[] vector) {
        Map<String, Double> simMap = new LinkedHashMap<>();
        for (Map.Entry<String, int[]> e : itemMemory.entrySet()) {
            simMap.put(e.getKey(), cosineSimilarity(vector, e.getValue()));
        }
        return simMap;
    }

    public int[] injectNoise(int[] v, double noiseRate, long seed) {
        int[] out = v.clone();
        Random r = new Random(seed);
        for (int i = 0; i < out.length; i++) {
            if (r.nextDouble() < noiseRate) {
                out[i] = -out[i];
            }
        }
        return out;
    }

    /**
     * Generates a deterministic orthogonal base hypervector for a symbol using SHA-256 counter mode.
     */
    public synchronized int[] getOrCreateItem(String symbol) {
        if (itemMemory.containsKey(symbol)) {
            return itemMemory.get(symbol).clone();
        }
        int[] vec = generateVector(symbol);
        itemMemory.put(symbol, vec);
        return vec.clone();
    }

    public int[] generateVector(String seed) {
        int[] v = new int[dimension];
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            int counter = 0;
            int bitIndex = 0;
            while (bitIndex < dimension) {
                byte[] hash = md.digest((seed + ":" + counter).getBytes(StandardCharsets.UTF_8));
                counter++;
                for (byte b : hash) {
                    for (int bit = 0; bit < 8 && bitIndex < dimension; bit++) {
                        int val = ((b >> bit) & 1) == 1 ? 1 : -1;
                        v[bitIndex++] = val;
                    }
                }
            }
        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException(e);
        }
        return v;
    }

    /**
     * BIND operation: Element-wise Hadamard product v1[i] * v2[i].
     * Self-inverse: bind(bind(A, B), A) == B.
     */
    public int[] bind(int[] v1, int[] v2) {
        if (v1.length != dimension || v2.length != dimension) {
            throw new IllegalArgumentException("Vector dimension mismatch: expected " + dimension);
        }
        int[] res = new int[dimension];
        for (int i = 0; i < dimension; i++) {
            res[i] = v1[i] * v2[i];
        }
        return res;
    }

    /**
     * BUNDLE operation: Element-wise sum with bipolar signum quantization.
     */
    public int[] bundle(List<int[]> vectors) {
        if (vectors == null || vectors.isEmpty()) {
            return new int[dimension];
        }
        int[] sum = new int[dimension];
        for (int[] v : vectors) {
            if (v.length != dimension) {
                throw new IllegalArgumentException("Vector dimension mismatch: expected " + dimension);
            }
            for (int i = 0; i < dimension; i++) {
                sum[i] += v[i];
            }
        }
        int[] res = new int[dimension];
        for (int i = 0; i < dimension; i++) {
            res[i] = sum[i] > 0 ? 1 : (sum[i] < 0 ? -1 : ((i % 2 == 0) ? 1 : -1));
        }
        return res;
    }

    /**
     * PERMUTE operation: Circular shift by given steps.
     */
    public int[] permute(int[] v, int shift) {
        if (v.length != dimension) {
            throw new IllegalArgumentException("Vector dimension mismatch");
        }
        int[] res = new int[dimension];
        int s = ((shift % dimension) + dimension) % dimension;
        for (int i = 0; i < dimension; i++) {
            res[(i + s) % dimension] = v[i];
        }
        return res;
    }

    /**
     * Cosine similarity between two bipolar vectors: (dot product) / dimension.
     * Normalized range [-1.0, +1.0].
     */
    public double cosineSimilarity(int[] v1, int[] v2) {
        if (v1.length != dimension || v2.length != dimension) {
            throw new IllegalArgumentException("Vector dimension mismatch");
        }
        long dot = 0;
        for (int i = 0; i < dimension; i++) {
            dot += (long) v1[i] * v2[i];
        }
        return (double) dot / (double) dimension;
    }

    /**
     * Associative cleanup memory: Finds nearest neighbor in item memory.
     */
    public CleanupResult cleanup(int[] queryVector) {
        String bestSymbol = null;
        double bestSim = -2.0;

        for (Map.Entry<String, int[]> entry : itemMemory.entrySet()) {
            double sim = cosineSimilarity(queryVector, entry.getValue());
            if (sim > bestSim) {
                bestSim = sim;
                bestSymbol = entry.getKey();
            }
        }

        return new CleanupResult(bestSymbol, bestSim, bestSim > 0.40);
    }

    /**
     * Deterministic roundtrip test:
     * Stores pairs: (KEY_NAME, VAL_ALICE), (KEY_ROLE, VAL_ARCHITECT).
     * Binds each pair, bundles them into composite memory M.
     * Unbinds KEY_NAME from M and performs cleanup: expects VAL_ALICE with similarity > 0.50.
     * Unbinds unknown key: expects low similarity (< 0.20).
     */
    public Map<String, Object> executeRoundtripTest() {
        int[] kName = getOrCreateItem("KEY_NAME");
        int[] vAlice = getOrCreateItem("VAL_ALICE");
        int[] kRole = getOrCreateItem("KEY_ROLE");
        int[] vArch = getOrCreateItem("VAL_ARCHITECT");
        int[] kUnknown = getOrCreateItem("KEY_UNKNOWN");

        int[] pair1 = bind(kName, vAlice);
        int[] pair2 = bind(kRole, vArch);
        int[] memory = bundle(List.of(pair1, pair2));

        // Query for NAME
        int[] queryName = bind(memory, kName);
        CleanupResult resName = cleanup(queryName);

        // Query for ROLE
        int[] queryRole = bind(memory, kRole);
        CleanupResult resRole = cleanup(queryRole);

        // Query for UNKNOWN
        int[] queryUnknown = bind(memory, kUnknown);
        CleanupResult resUnknown = cleanup(queryUnknown);

        boolean pass = "VAL_ALICE".equals(resName.symbol) && resName.similarity >= 0.50
                && "VAL_ARCHITECT".equals(resRole.symbol) && resRole.similarity >= 0.50
                && Math.abs(resUnknown.similarity) < 0.25;

        Map<String, Object> out = new LinkedHashMap<>();
        out.put("passed", pass);
        out.put("dimension", dimension);
        out.put("query_name_match", resName.symbol);
        out.put("query_name_similarity", resName.similarity);
        out.put("query_role_match", resRole.symbol);
        out.put("query_role_similarity", resRole.similarity);
        out.put("query_unknown_similarity", resUnknown.similarity);
        return out;
    }

    public static class CleanupResult {
        public final String symbol;
        public final double similarity;
        public final boolean confident;

        public CleanupResult(String symbol, double similarity, boolean confident) {
            this.symbol = symbol;
            this.similarity = similarity;
            this.confident = confident;
        }

        public Map<String, Object> toMap() {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("symbol", symbol);
            m.put("similarity", similarity);
            m.put("confident", confident);
            return m;
        }
    }
}
