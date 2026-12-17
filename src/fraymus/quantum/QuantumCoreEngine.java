package fraymus.quantum;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import java.util.*;

/**
 * QuantumCoreEngine — Real cryptographic HKDF-SHA256 (RFC 5869) and statevector
 * quantum simulation with gate operations (X, Y, Z, H, S, CNOT) and Bell state coherence verification.
 */
public class QuantumCoreEngine {

    // ─── 1. RFC 5869 HKDF-SHA256 ───

    public static byte[] hmacSha256(byte[] key, byte[] data) {
        try {
            Mac mac = Mac.getInstance("HmacSHA256");
            mac.init(new SecretKeySpec(key, "HmacSHA256"));
            return mac.doFinal(data);
        } catch (NoSuchAlgorithmException | InvalidKeyException e) {
            throw new RuntimeException("HMAC-SHA256 failure: " + e.getMessage(), e);
        }
    }

    public static byte[] hkdfExtract(byte[] salt, byte[] ikm) {
        if (salt == null || salt.length == 0) {
            salt = new byte[32]; // 32 zeros
        }
        return hmacSha256(salt, ikm);
    }

    public static byte[] hkdfExpand(byte[] prk, byte[] info, int length) {
        if (length < 1 || length > 255 * 32) {
            throw new IllegalArgumentException("HKDF length out of range: " + length);
        }
        if (info == null) info = new byte[0];

        byte[] okm = new byte[length];
        byte[] t = new byte[0];
        int generated = 0;
        byte round = 1;

        while (generated < length) {
            byte[] input = new byte[t.length + info.length + 1];
            System.arraycopy(t, 0, input, 0, t.length);
            System.arraycopy(info, 0, input, t.length, info.length);
            input[input.length - 1] = round;

            t = hmacSha256(prk, input);
            int toCopy = Math.min(t.length, length - generated);
            System.arraycopy(t, 0, okm, generated, toCopy);
            generated += toCopy;
            round++;
        }
        return okm;
    }

    public static byte[] hkdf(byte[] salt, byte[] ikm, byte[] info, int length) {
        byte[] prk = hkdfExtract(salt, ikm);
        return hkdfExpand(prk, info, length);
    }

    // ─── 2. STATEVECTOR QUANTUM SIMULATOR (N <= 8) ───

    public static class Complex {
        public double real;
        public double imag;

        public Complex(double real, double imag) {
            this.real = real;
            this.imag = imag;
        }

        public double magnitudeSquared() {
            return real * real + imag * imag;
        }

        public Complex add(Complex o) {
            return new Complex(this.real + o.real, this.imag + o.imag);
        }

        public Complex multiply(Complex o) {
            return new Complex(this.real * o.real - this.imag * o.imag, this.real * o.imag + this.imag * o.real);
        }

        public Complex scale(double factor) {
            return new Complex(this.real * factor, this.imag * factor);
        }
    }

    public static class StatevectorSimulator {
        private final int numQubits;
        private final int stateCount;
        private final Complex[] state;

        public StatevectorSimulator(int numQubits) {
            if (numQubits < 1 || numQubits > 8) {
                throw new IllegalArgumentException("Simulator supports 1 to 8 qubits, got: " + numQubits);
            }
            this.numQubits = numQubits;
            this.stateCount = 1 << numQubits;
            this.state = new Complex[stateCount];
            reset();
        }

        public void reset() {
            for (int i = 0; i < stateCount; i++) {
                state[i] = new Complex(0.0, 0.0);
            }
            state[0] = new Complex(1.0, 0.0); // |0...0>
        }

        public void applyHadamard(int targetQubit) {
            double invSqrt2 = 1.0 / Math.sqrt(2.0);
            int step = 1 << targetQubit;
            for (int i = 0; i < stateCount; i += (step << 1)) {
                for (int j = 0; j < step; j++) {
                    int idx0 = i + j;
                    int idx1 = idx0 + step;
                    Complex c0 = state[idx0];
                    Complex c1 = state[idx1];

                    state[idx0] = new Complex((c0.real + c1.real) * invSqrt2, (c0.imag + c1.imag) * invSqrt2);
                    state[idx1] = new Complex((c0.real - c1.real) * invSqrt2, (c0.imag - c1.imag) * invSqrt2);
                }
            }
        }

        public void applyPauliX(int targetQubit) {
            int step = 1 << targetQubit;
            for (int i = 0; i < stateCount; i += (step << 1)) {
                for (int j = 0; j < step; j++) {
                    int idx0 = i + j;
                    int idx1 = idx0 + step;
                    Complex tmp = state[idx0];
                    state[idx0] = state[idx1];
                    state[idx1] = tmp;
                }
            }
        }

        public void applyPauliZ(int targetQubit) {
            int step = 1 << targetQubit;
            for (int i = 0; i < stateCount; i += (step << 1)) {
                for (int j = 0; j < step; j++) {
                    int idx1 = i + j + step;
                    state[idx1] = new Complex(-state[idx1].real, -state[idx1].imag);
                }
            }
        }

        public void applyPauliY(int targetQubit) {
            int step = 1 << targetQubit;
            for (int i = 0; i < stateCount; i += (step << 1)) {
                for (int j = 0; j < step; j++) {
                    int idx0 = i + j;
                    int idx1 = idx0 + step;
                    Complex c0 = state[idx0];
                    Complex c1 = state[idx1];
                    // Y|0> = i|1>, Y|1> = -i|0>
                    state[idx0] = new Complex(c1.imag, -c1.real);
                    state[idx1] = new Complex(-c0.imag, c0.real);
                }
            }
        }

        public void applyPhaseS(int targetQubit) {
            int step = 1 << targetQubit;
            for (int i = 0; i < stateCount; i += (step << 1)) {
                for (int j = 0; j < step; j++) {
                    int idx1 = i + j + step;
                    Complex c1 = state[idx1];
                    // S|1> = i|1>
                    state[idx1] = new Complex(-c1.imag, c1.real);
                }
            }
        }

        public void applyCNOT(int controlQubit, int targetQubit) {
            if (controlQubit == targetQubit) throw new IllegalArgumentException("Control and target must differ");
            int ctrlMask = 1 << controlQubit;
            int tgtMask = 1 << targetQubit;

            for (int i = 0; i < stateCount; i++) {
                if ((i & ctrlMask) != 0 && (i & tgtMask) == 0) {
                    int paired = i | tgtMask;
                    Complex tmp = state[i];
                    state[i] = state[paired];
                    state[paired] = tmp;
                }
            }
        }

        public double[] getProbabilities() {
            double[] probs = new double[stateCount];
            for (int i = 0; i < stateCount; i++) {
                probs[i] = state[i].magnitudeSquared();
            }
            return probs;
        }

        public Map<String, Double> getBasisProbabilities() {
            Map<String, Double> map = new LinkedHashMap<>();
            double[] p = getProbabilities();
            for (int i = 0; i < stateCount; i++) {
                String bin = String.format("%" + numQubits + "s", Integer.toBinaryString(i)).replace(' ', '0');
                if (p[i] > 1e-9) {
                    map.put("|" + bin + ">", Math.round(p[i] * 10000.0) / 10000.0);
                }
            }
            return map;
        }
    }

    /**
     * Executes Bell State (|00> + |11>)/sqrt(2) synthesis and verifies quantum phase coherence.
     */
    public static Map<String, Object> verifyBellStateCoherence() {
        StatevectorSimulator sim = new StatevectorSimulator(2);
        // Step 1: H on qubit 0
        sim.applyHadamard(0);
        // Step 2: CNOT with control 0, target 1
        sim.applyCNOT(0, 1);

        double[] zProbs = sim.getProbabilities();
        boolean zBasisPass = Math.abs(zProbs[0] - 0.5) < 1e-6    // |00>
                && Math.abs(zProbs[3] - 0.5) < 1e-6              // |11>
                && zProbs[1] < 1e-9 && zProbs[2] < 1e-9;         // |01>, |10| == 0

        // Step 3: Rotate into X basis (apply H on both qubits) to verify phase coherence
        sim.applyHadamard(0);
        sim.applyHadamard(1);
        double[] xProbs = sim.getProbabilities();

        // In pure entangled Bell state, H*H gives (|00> + |11>)/sqrt(2).
        // If it were a classical mixed state 0.5|00><00| + 0.5|11><11|, xProbs would be 0.25 on all 4 states!
        boolean xBasisPass = Math.abs(xProbs[0] - 0.5) < 1e-6
                && Math.abs(xProbs[3] - 0.5) < 1e-6
                && xProbs[1] < 1e-9 && xProbs[2] < 1e-9;

        boolean entangled = zBasisPass && xBasisPass;

        Map<String, Object> res = new LinkedHashMap<>();
        res.put("entangled", entangled);
        res.put("state", "|Phi+> = (|00> + |11>) / sqrt(2)");
        res.put("z_basis_probabilities", Map.of("|00>", zProbs[0], "|01>", zProbs[1], "|10>", zProbs[2], "|11>", zProbs[3]));
        res.put("x_basis_probabilities", Map.of("|00>", xProbs[0], "|01>", xProbs[1], "|10>", xProbs[2], "|11>", xProbs[3]));
        res.put("phase_coherence_verified", xBasisPass);
        res.put("classical_mixture_refuted", xBasisPass && xProbs[1] < 1e-6);

        return res;
    }
}
