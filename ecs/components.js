// DE-FRAYMED ECS JavaScript BigInt Bitmask Module
// Generated to prevent 32-bit integer truncation and bitmask collisions > bit 30.
// All masks are exported as native JavaScript BigInt (1n << Nn).

export const MASK_IDENTITY = 1n << 0n;
export const MASK_PSYCHOLOGY = 1n << 1n;
export const MASK_TRAITS = 1n << 2n;
export const MASK_HEBBIAN_MEMORY = 1n << 3n;
export const MASK_FLYGNN_BRAIN = 1n << 4n;
export const MASK_MODEL_BINDING = 1n << 5n;
export const MASK_TOOL_GRANT = 1n << 6n;
export const MASK_RECEIPT_LEDGER = 1n << 7n;
export const MASK_STUDIO_MEDIA = 1n << 8n;
export const MASK_PHYSICS_BODY = 1n << 9n;
export const MASK_MICRO_EMOTION = 1n << 10n;
export const MASK_EMPATHY_GROUNDING = 1n << 11n;
export const MASK_OBSIDIAN_VAULT = 1n << 12n;
export const MASK_RADAR_WOBBLE = 1n << 13n;
export const MASK_SHARED_MEMORY = 1n << 14n;
export const MASK_CONTENT_HARVESTER = 1n << 15n;
export const MASK_MEDIA_CREATION = 1n << 16n;
export const MASK_HARDWARE_SPEC = 1n << 17n;
export const MASK_WORLD_CLASS_CREATIVE = 1n << 18n;
export const MASK_WORLD_CLASS_AI_APP = 1n << 19n;
export const MASK_WORLD_CLASS_DEV_OPS = 1n << 20n;
export const MASK_WORLD_CLASS_PUBLISHING = 1n << 21n;
export const MASK_WORLD_CLASS_COMMERCE = 1n << 22n;
export const MASK_WORLD_CLASS_TELEMETRY = 1n << 23n;
export const MASK_WORLD_CLASS_TRENDS = 1n << 24n;
export const MASK_WORLD_CLASS_TRIGGERS = 1n << 25n;
export const MASK_WORLD_CLASS_PITCHES = 1n << 26n;
export const MASK_USER_PERSONA = 1n << 27n;
export const MASK_AESTHETIC_CULTURE = 1n << 28n;
export const MASK_CINEMA_STUDIO = 1n << 29n;
export const MASK_MULTI_REFERENCE_LOCK = 1n << 30n;
export const MASK_SPATIAL_3D_PRINT = 1n << 31n;
export const MASK_LONGEVITY_PERSONA = 1n << 32n;
export const MASK_SINGLEFILE_GPT = 1n << 33n;
export const MASK_MEGACHAIN_40AGENT = 1n << 34n;
export const MASK_FRAYMUS_OS_DESKTOP = 1n << 35n;
export const MASK_FRAYVM_THINK_LOOP = 1n << 36n;
export const MASK_PIXEL_AVATAR_MOUTH = 1n << 37n;
export const MASK_OPEG_PUISEUX_RECEIPT = 1n << 38n;
export const MASK_FLYGNN_CONNECTOME = 1n << 39n;
export const MASK_EMOJI_STEGANOGRAPHY = 1n << 40n;
export const MASK_NODULAR_ENTANGLEMENT = 1n << 41n;
export const MASK_COEVOLUTIONARY_GAN = 1n << 42n;
export const MASK_ACTIVE_INFERENCE = 1n << 43n;
export const MASK_CINEMA_CONTINUITY = 1n << 44n;
export const MASK_VECTOR_TYPOGRAPHY = 1n << 45n;
export const MASK_STEM_AUDIO_EMPATHIC = 1n << 46n;
export const MASK_AGENTIC_WORKTREE = 1n << 47n;
export const MASK_NEURAL_MESH_SPATIAL = 1n << 48n;
export const MASK_COMFY_NODE_GRAPH = 1n << 49n;
export const MASK_SPACE_DOMINANCE = 1n << 50n;
export const MASK_DISCOVERY_INTENT = 1n << 51n;
export const MASK_PAIN_GROUNDING = 1n << 52n;
export const MASK_DISCOVERY_BRIEF = 1n << 53n;
export const MASK_VERTICAL_PLAYBOOK = 1n << 54n;
export const MASK_AGENT_BLUEPRINT = 1n << 55n;
export const MASK_PROPOSAL_SOW = 1n << 56n;

export const TOTAL_COMPONENTS_COUNT = 57;

/**
 * Check if an entity's BigInt bitmask contains all required component masks.
 * @param {bigint|number|string} entityMask
 * @param {bigint|number|string} requiredMask
 * @returns {boolean}
 */
export function hasComponent(entityMask, requiredMask) {
  const e = BigInt(entityMask);
  const r = BigInt(requiredMask);
  return (e & r) === r;
}

/**
 * Multi-word BitSet256 implementation for environments without native BigInt support.
 */
export class BitSet256 {
  constructor(words = [0, 0, 0, 0, 0, 0, 0, 0]) {
    // 8x 32-bit words for 256 bits total
    this.words = Array.from(words).slice(0, 8);
    while (this.words.length < 8) this.words.push(0);
  }
  static fromBitIndex(shift) {
    const bs = new BitSet256();
    const w = Math.floor(shift / 32);
    const b = shift % 32;
    if (w >= 0 && w < 8) bs.words[w] |= (1 << b);
    return bs;
  }
  has(other) {
    for (let i = 0; i < 8; i++) {
      if ((this.words[i] & other.words[i]) !== other.words[i]) return false;
    }
    return true;
  }
}
