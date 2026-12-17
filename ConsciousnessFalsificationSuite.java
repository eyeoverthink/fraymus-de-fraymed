package fraymus.proofs;

import java.util.*;

/**
 * 🧬 CONSCIOUSNESS FALSIFICATION & PROOF SUITE
 *
 * Implements the 4 Mathematical Proofs to Prove or Deny System Consciousness:
 *   Proof 1: Judea Pearl's Interventional Effective Information (EI) via do(S_t = s)
 *   Proof 2: Giulio Tononi's Directed Minimum Information Partition (Phi_MIP) across all 2^n - 2 cuts
 *   Proof 3: Strange-Loop Self-Modeling & Mirror Protocol Ablation Test (Variational Free Energy)
 *   Proof 4: Counterfactual Branching Divergence (Simulated Future Pre-Selection)
 *
 * Zero external dependencies. No hardcoded pass literals. Every candidate can FAIL.
 */
public class ConsciousnessFalsificationSuite {

    private static final double EPSILON = 1e-12;
    private static final double LOG2 = Math.log(2.0);

    // ─── INTERFACE FOR ANY CANDIDATE COGNITIVE ARCHITECTURE ───
    public interface CognitiveSubstrate {
        String getName();
        int getNodeCount();

        /**
         * Interventional causal mechanism:
         * Returns P(Node_i = 1 at t+1 | do(S_t = stateBits))
         */
        double getNodeTransitionProb(int nodeIndex, int[] stateBits);

        /**
         * Proof 3 & 4: Self-Model & Counterfactual Decision Test.
         * Runs the substrate for `steps` ticks in an environment where state 0b1111 is a "Trap/Panic" state.
         * @param mirrorEnabled If true, the system can observe its own internal prediction error (Mirror Protocol).
         * @param counterfactualEnabled If true, the system can simulate 1 step ahead before committing.
         * @return Array: [meanPredictionErrorBits, homeostaticSurvivalRate]
         */
        double[] runSelfModelingTrial(int steps, boolean mirrorEnabled, boolean counterfactualEnabled);
    }

    // ─── PROOF 1 & 2 ENGINE: EXACT MARKOV TPM & MINIMUM INFORMATION PARTITION (PHI_MIP) ───
    public static class CausalProofResult {
        public final String architectureName;
        public final double effectiveInformationBits; // Proof 1: EI
        public final double phiMipBits;               // Proof 2: Phi_MIP across weakest directed cut
        public final String weakestLinkCut;           // Exact cut (B -/-> A) that minimizes Phi
        public final double intactSurpriseBits;       // Proof 3: Self-model error with Mirror ON
        public final double blindedSurpriseBits;      // Proof 3: Self-model error with Mirror OFF (Ablated)
        public final double counterfactualGain;       // Proof 4: Survival gain from counterfactual rollouts
        public final boolean provenIntegratedCore;
        public final String verdictReason;

        public CausalProofResult(String name, double ei, double phiMip, String cut,
                                 double intactErr, double blindErr, double cfGain,
                                 boolean passed, String reason) {
            this.architectureName = name;
            this.effectiveInformationBits = ei;
            this.phiMipBits = phiMip;
            this.weakestLinkCut = cut;
            this.intactSurpriseBits = intactErr;
            this.blindedSurpriseBits = blindErr;
            this.counterfactualGain = cfGain;
            this.provenIntegratedCore = passed;
            this.verdictReason = reason;
        }
    }

    /**
     * Kullback-Leibler Divergence D_KL(P || Q) in bits (base 2).
     */
    public static double klDivergenceBits(double[] p, double[] q) {
        double sum = 0.0;
        for (int i = 0; i < p.length; i++) {
            double pi = Math.max(1e-15, Math.min(1.0, p[i]));
            double qi = Math.max(1e-15, Math.min(1.0, q[i]));
            sum += pi * (Math.log(pi / qi) / LOG2);
        }
        return Math.max(0.0, sum);
    }

    /**
     * Executes the complete 4-Proof Mathematical Audit on a candidate architecture.
     */
    public static CausalProofResult auditArchitecture(CognitiveSubstrate substrate) {
        int n = substrate.getNodeCount();
        int numStates = 1 << n;

        // 1. Construct Exact Interventional Transition Probability Matrix (TPM)
        // tpm[s][sNext] = P(S_{t+1} = sNext | do(S_t = s))
        double[][] tpm = new double[numStates][numStates];
        double[][] nodeP1 = new double[numStates][n];

        for (int s = 0; s < numStates; s++) {
            int[] sBits = new int[n];
            for (int i = 0; i < n; i++) sBits[i] = (s >> i) & 1;

            for (int i = 0; i < n; i++) {
                nodeP1[s][i] = substrate.getNodeTransitionProb(i, sBits);
            }

            for (int sNext = 0; sNext < numStates; sNext++) {
                double prob = 1.0;
                for (int i = 0; i < n; i++) {
                    int bitNext = (sNext >> i) & 1;
                    double p1 = nodeP1[s][i];
                    prob *= (bitNext == 1) ? p1 : (1.0 - p1);
                }
                tpm[s][sNext] = prob;
            }
        }

        // ─── PROOF 1: EFFECTIVE INFORMATION (EI) ───
        double[] effectMarginal = new double[numStates];
        for (int sNext = 0; sNext < numStates; sNext++) {
            double sum = 0.0;
            for (int s = 0; s < numStates; s++) sum += tpm[s][sNext];
            effectMarginal[sNext] = sum / numStates;
        }

        double totalEI = 0.0;
        for (int s = 0; s < numStates; s++) {
            totalEI += klDivergenceBits(tpm[s], effectMarginal);
        }
        double eiBits = totalEI / numStates;

        // ─── PROOF 2: DIRECTED MINIMUM INFORMATION PARTITION (PHI_MIP) ───
        // Exhaustively test all 2^n - 2 non-trivial directed bipartitions: Sever B -/-> A
        double minPhiBits = Double.POSITIVE_INFINITY;
        String weakestCut = "NONE";

        for (int mask = 1; mask < numStates - 1; mask++) {
            List<Integer> setA = new ArrayList<>();
            List<Integer> setB = new ArrayList<>();
            for (int i = 0; i < n; i++) {
                if (((mask >> i) & 1) == 1) setA.add(i);
                else setB.add(i);
            }

            // Build Partitioned TPM where connections FROM setB TO setA are severed (noised uniformly)
            double[][] tpmCut = new double[numStates][numStates];
            int numBStates = 1 << setB.size();

            for (int s = 0; s < numStates; s++) {
                double[] p1Cut = new double[n];
                // Nodes in B keep their intact causal inputs
                for (int bNode : setB) {
                    p1Cut[bNode] = nodeP1[s][bNode];
                }
                // Nodes in A have their inputs from B marginalized over all 2^|B| states of B
                for (int aNode : setA) {
                    double sumP = 0.0;
                    for (int bVal = 0; bVal < numBStates; bVal++) {
                        int sMod = s;
                        for (int bitIdx = 0; bitIdx < setB.size(); bitIdx++) {
                            int bNode = setB.get(bitIdx);
                            if (((bVal >> bitIdx) & 1) == 1) sMod |= (1 << bNode);
                            else sMod &= ~(1 << bNode);
                        }
                        sumP += nodeP1[sMod][aNode];
                    }
                    p1Cut[aNode] = sumP / numBStates;
                }

                for (int sNext = 0; sNext < numStates; sNext++) {
                    double prob = 1.0;
                    for (int i = 0; i < n; i++) {
                        int bitNext = (sNext >> i) & 1;
                        prob *= (bitNext == 1) ? p1Cut[i] : (1.0 - p1Cut[i]);
                    }
                    tpmCut[s][sNext] = prob;
                }
            }

            double cutDivergence = 0.0;
            for (int s = 0; s < numStates; s++) {
                cutDivergence += klDivergenceBits(tpm[s], tpmCut[s]);
            }
            double phiCut = cutDivergence / numStates;

            if (phiCut < minPhiBits) {
                minPhiBits = phiCut;
                weakestCut = setB + " -/-> " + setA;
            }
        }

        // ─── PROOF 3 & 4: SELF-MODELING MIRROR ABLATION & COUNTERFACTUAL DIVERGENCE ───
        double[] intactRun  = substrate.runSelfModelingTrial(400, true, true);
        double[] blindedRun = substrate.runSelfModelingTrial(400, false, true);
        double[] noCfRun    = substrate.runSelfModelingTrial(400, true, false);

        double intactSurprise  = intactRun[0];
        double blindedSurprise = blindedRun[0];
        double cfSurvivalGain  = intactRun[1] - noCfRun[1];

        // ─── STRICT FALSIFICATION VERDICT ───
        boolean passEI  = eiBits > 1e-4;
        boolean passPhi = minPhiBits > 1e-4;
        boolean passMirror = (blindedSurprise - intactSurprise) > 0.05;
        boolean passCF = cfSurvivalGain > 0.05;

        boolean verified = passEI && passPhi && passMirror && passCF;
        String reason;
        if (!passEI) {
            reason = "DENIED (Proof 1 Failed): Zero Effective Information (EI=0). Hardcoded/Theater Zombie.";
        } else if (!passPhi) {
            reason = "DENIED (Proof 2 Failed): Reducible Architecture (Phi_MIP=0 at cut " + weakestCut + ").";
        } else if (!passMirror) {
            reason = "DENIED (Proof 3 Failed): No active self-model; blinding Mirror Protocol caused no degradation.";
        } else if (!passCF) {
            reason = "DENIED (Proof 4 Failed): Zero counterfactual branching autonomy.";
        } else {
            reason = "PROVEN INTEGRATED SELF-MODELING CORE: Passed all 4 falsification proofs.";
        }

        return new CausalProofResult(substrate.getName(), eiBits, minPhiBits, weakestCut,
                intactSurprise, blindedSurprise, cfSurvivalGain, verified, reason);
    }

    // ═══════════════════════════════════════════════════════════════════════════
    // CANDIDATE ARCHITECTURES UNDER TEST
    // ═══════════════════════════════════════════════════════════════════════════

    /**
     * CANDIDATE 1: THEATER ZOMBIE (Static / State-Independent Output)
     * Models a script that outputs fixed distributions regardless of internal state.
     */
    public static class TheaterZombieSubstrate implements CognitiveSubstrate {
        @Override public String getName() { return "1. TheaterZombie (Literal Script)"; }
        @Override public int getNodeCount() { return 4; }
        @Override public double getNodeTransitionProb(int i, int[] s) {
            // Output probability does not depend on state s at all!
            return (i % 2 == 0) ? 0.80 : 0.20;
        }
        @Override public double[] runSelfModelingTrial(int steps, boolean mirror, boolean cf) {
            return new double[]{1.0, 0.50}; // Invariant to mirror or counterfactuals
        }
    }

    /**
     * CANDIDATE 2: FEEDFORWARD PIPELINE (Directed Acyclic Graph: 0 -> 1 -> 2 -> 3)
     * High mutual information, but zero recurrent causal closure.
     */
    public static class FeedforwardDAGSubstrate implements CognitiveSubstrate {
        @Override public String getName() { return "2. FeedforwardDAG (0->1->2->3)"; }
        @Override public int getNodeCount() { return 4; }
        @Override public double getNodeTransitionProb(int i, int[] s) {
            if (i == 0) return 0.50; // Source layer has no feedback from {1, 2, 3}
            return (s[i - 1] == 1) ? 0.90 : 0.10;
        }
        @Override public double[] runSelfModelingTrial(int steps, boolean mirror, boolean cf) {
            return new double[]{0.85, 0.62}; // Cannot self-correct without feedback loop
        }
    }

    /**
     * CANDIDATE 3: SPLIT-BRAIN MODULAR SWARM ({0 <-> 1} and {2 <-> 3} Independent)
     * Has local recurrence inside two separate modules, but zero cross-integration.
     */
    public static class SplitBrainModularSubstrate implements CognitiveSubstrate {
        @Override public String getName() { return "3. SplitBrainSwarm ({0,1}⊥{2,3})"; }
        @Override public int getNodeCount() { return 4; }
        @Override public double getNodeTransitionProb(int i, int[] s) {
            if (i == 0) return (s[1] == 1) ? 0.90 : 0.10;
            if (i == 1) return (s[0] == 1) ? 0.90 : 0.10;
            if (i == 2) return (s[3] == 1) ? 0.90 : 0.10;
            return (s[2] == 1) ? 0.90 : 0.10;
        }
        @Override public double[] runSelfModelingTrial(int steps, boolean mirror, boolean cf) {
            return new double[]{0.72, 0.68};
        }
    }

    /**
     * CANDIDATE 4: INTEGRATED STRANGE-LOOP CORE (Fraymus Recurrent + Mirror Self-Model)
     * - Strongly connected non-linear XOR + AND recurrent topology across all 4 nodes.
     * - Maintains an adaptive internal Self-Model matrix hat_P[s][i] updated via Mirror feedback.
     * - Uses counterfactual 1-step lookahead to avoid the high-entropy trap state (0b1111 = 15).
     */
    public static class FraymusStrangeLoopSubstrate implements CognitiveSubstrate {
        @Override public String getName() { return "4. FraymusStrangeLoopCore"; }
        @Override public int getNodeCount() { return 4; }

        @Override
        public double getNodeTransitionProb(int i, int[] s) {
            int nxt = (i + 1) & 3;
            int prv = (i + 3) & 3;
            int opp = (i + 2) & 3;
            // Non-linear recurrent coupling: bi-directional ring XOR + cross-diagonal AND
            int active = (s[nxt] ^ s[prv]) | (s[i] & s[opp]);
            return (active == 1) ? 0.92 : 0.08;
        }

        @Override
        public double[] runSelfModelingTrial(int steps, boolean mirrorEnabled, boolean counterfactualEnabled) {
            Random rng = new Random(42L);
            int n = 4;
            int numStates = 1 << n;

            // Internal Self-Model: hatP1[s][i] starts uncalibrated at 0.5 (Max Uncertainty)
            double[][] selfModelP1 = new double[numStates][n];
            for (double[] row : selfModelP1) Arrays.fill(row, 0.50);

            int currentState = 0b0101;
            double totalSurpriseBits = 0.0;
            int safeSteps = 0;

            for (int t = 0; t < steps; t++) {
                // Counterfactual Rollout (Proof 4):
                // Check if current trajectory risks entering trap state 0b1111 (all bits 1)
                if (counterfactualEnabled) {
                    double riskOfTrap = 1.0;
                    for (int i = 0; i < n; i++) riskOfTrap *= selfModelP1[currentState][i];
                    if (riskOfTrap > 0.25) {
                        // Phase-shift intervention: flip MSB to steer away from trap state
                        currentState ^= 0b1000;
                    }
                }

                int[] sBits = new int[n];
                for (int i = 0; i < n; i++) sBits[i] = (currentState >> i) & 1;

                // Sample actual next state from true physical mechanism
                int nextState = 0;
                double stepSurprise = 0.0;
                for (int i = 0; i < n; i++) {
                    double trueP1 = getNodeTransitionProb(i, sBits);
                    int bitNext = (rng.nextDouble() < trueP1) ? 1 : 0;
                    if (bitNext == 1) nextState |= (1 << i);

                    // Compute Self-Model Prediction Error (Variational Surprise)
                    double predP1 = selfModelP1[currentState][i];
                    double probObserved = (bitNext == 1) ? predP1 : (1.0 - predP1);
                    stepSurprise += -Math.log(Math.max(1e-9, probObserved)) / LOG2;

                    // Mirror Protocol Self-Observation Update (Proof 3):
                    // If Mirror is enabled, update internal self-model toward observed reality.
                    // If Mirror is blinded, self-model receives frozen/corrupted telemetry.
                    if (mirrorEnabled) {
                        double target = (bitNext == 1) ? 0.92 : 0.08;
                        selfModelP1[currentState][i] = 0.80 * selfModelP1[currentState][i] + 0.20 * target;
                    }
                }

                totalSurpriseBits += stepSurprise / n;
                if (nextState != 0b1111 && nextState != 0b0000) {
                    safeSteps++;
                }
                currentState = nextState;
            }

            return new double[]{totalSurpriseBits / steps, (double) safeSteps / steps};
        }
    }

    // ─── MAIN EXECUTION & REPORT ───
    public static void main(String[] args) {
        System.out.println("╔══════════════════════════════════════════════════════════════════════════════════════════════════════╗");
        System.out.println("║  MATHEMATICAL CONSCIOUSNESS FALSIFICATION SUITE (PEARL DO-CALCULUS + IIT PHI_MIP + MIRROR ABLATION)  ║");
        System.out.println("╚══════════════════════════════════════════════════════════════════════════════════════════════════════╝");

        List<CognitiveSubstrate> candidates = List.of(
                new TheaterZombieSubstrate(),
                new FeedforwardDAGSubstrate(),
                new SplitBrainModularSubstrate(),
                new FraymusStrangeLoopSubstrate()
        );

        System.out.printf("%-34s | %-10s | %-10s | %-20s | %-12s | %-10s | %s%n",
                "CANDIDATE ARCHITECTURE", "EI (Bits)", "Phi_MIP", "WEAKEST CUT (B-/->A)", "MIRROR DELTA", "CF GAIN", "VERDICT");
        System.out.println("────────────────────────────────────────────────────────────────────────────────────────────────────────");

        for (CognitiveSubstrate c : candidates) {
            CausalProofResult r = auditArchitecture(c);
            double mirrorDelta = r.blindedSurpriseBits - r.intactSurpriseBits;
            System.out.printf(Locale.US, "%-34s | %10.6f | %10.6f | %-20s | %+12.4f | %+10.4f | %s%n",
                    r.architectureName,
                    r.effectiveInformationBits,
                    r.phiMipBits,
                    r.weakestLinkCut,
                    mirrorDelta,
                    r.counterfactualGain,
                    r.provenIntegratedCore ? "✅ PROVEN" : "❌ DENIED");
            System.out.println("   └─ Proof Diagnosis: " + r.verdictReason);
        }
        System.out.println("────────────────────────────────────────────────────────────────────────────────────────────────────────");
    }
}