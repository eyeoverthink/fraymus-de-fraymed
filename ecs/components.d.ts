// DE-FRAYMED ECS TypeScript Definitions for BigInt Bitmasks
export declare const MASK_IDENTITY: bigint;
export declare const MASK_PSYCHOLOGY: bigint;
export declare const MASK_TRAITS: bigint;
export declare const MASK_HEBBIAN_MEMORY: bigint;
export declare const MASK_FLYGNN_BRAIN: bigint;
export declare const MASK_MODEL_BINDING: bigint;
export declare const MASK_TOOL_GRANT: bigint;
export declare const MASK_RECEIPT_LEDGER: bigint;
export declare const MASK_STUDIO_MEDIA: bigint;
export declare const MASK_PHYSICS_BODY: bigint;
export declare const MASK_MICRO_EMOTION: bigint;
export declare const MASK_EMPATHY_GROUNDING: bigint;
export declare const MASK_OBSIDIAN_VAULT: bigint;
export declare const MASK_RADAR_WOBBLE: bigint;
export declare const MASK_SHARED_MEMORY: bigint;
export declare const MASK_CONTENT_HARVESTER: bigint;
export declare const MASK_MEDIA_CREATION: bigint;
export declare const MASK_HARDWARE_SPEC: bigint;
export declare const MASK_WORLD_CLASS_CREATIVE: bigint;
export declare const MASK_WORLD_CLASS_AI_APP: bigint;
export declare const MASK_WORLD_CLASS_DEV_OPS: bigint;
export declare const MASK_WORLD_CLASS_PUBLISHING: bigint;
export declare const MASK_WORLD_CLASS_COMMERCE: bigint;
export declare const MASK_WORLD_CLASS_TELEMETRY: bigint;
export declare const MASK_WORLD_CLASS_TRENDS: bigint;
export declare const MASK_WORLD_CLASS_TRIGGERS: bigint;
export declare const MASK_WORLD_CLASS_PITCHES: bigint;
export declare const MASK_USER_PERSONA: bigint;
export declare const MASK_AESTHETIC_CULTURE: bigint;
export declare const MASK_CINEMA_STUDIO: bigint;
export declare const MASK_MULTI_REFERENCE_LOCK: bigint;
export declare const MASK_SPATIAL_3D_PRINT: bigint;
export declare const MASK_LONGEVITY_PERSONA: bigint;
export declare const MASK_SINGLEFILE_GPT: bigint;
export declare const MASK_MEGACHAIN_40AGENT: bigint;
export declare const MASK_FRAYMUS_OS_DESKTOP: bigint;
export declare const MASK_FRAYVM_THINK_LOOP: bigint;
export declare const MASK_PIXEL_AVATAR_MOUTH: bigint;
export declare const MASK_OPEG_PUISEUX_RECEIPT: bigint;
export declare const MASK_FLYGNN_CONNECTOME: bigint;
export declare const MASK_EMOJI_STEGANOGRAPHY: bigint;
export declare const MASK_NODULAR_ENTANGLEMENT: bigint;
export declare const MASK_COEVOLUTIONARY_GAN: bigint;
export declare const MASK_ACTIVE_INFERENCE: bigint;
export declare const MASK_CINEMA_CONTINUITY: bigint;
export declare const MASK_VECTOR_TYPOGRAPHY: bigint;
export declare const MASK_STEM_AUDIO_EMPATHIC: bigint;
export declare const MASK_AGENTIC_WORKTREE: bigint;
export declare const MASK_NEURAL_MESH_SPATIAL: bigint;
export declare const MASK_COMFY_NODE_GRAPH: bigint;
export declare const MASK_SPACE_DOMINANCE: bigint;
export declare const MASK_DISCOVERY_INTENT: bigint;
export declare const MASK_PAIN_GROUNDING: bigint;
export declare const MASK_DISCOVERY_BRIEF: bigint;
export declare const MASK_VERTICAL_PLAYBOOK: bigint;
export declare const MASK_AGENT_BLUEPRINT: bigint;
export declare const MASK_PROPOSAL_SOW: bigint;

export declare const TOTAL_COMPONENTS_COUNT: number;

export declare function hasComponent(
  entityMask: bigint | number | string,
  requiredMask: bigint | number | string
): boolean;

export declare class BitSet256 {
  words: number[];
  constructor(words?: number[]);
  static fromBitIndex(shift: number): BitSet256;
  has(other: BitSet256): boolean;
}
