export type PermissionScope = 'read' | 'write' | 'network' | 'exec' | 'browser' | 'gpu' | 'remote';

export interface PermissionGrant {
  sessionId: string;
  scopes: PermissionScope[];
  sandboxEnabled: boolean;        // Default: true
  allowedPaths: string[];         // Confined to /workspace/...
  signature: string;              // Signed handoff token; unsigned = REJECTED
}

export interface ToolReceipt {
  receiptId: string;
  correlationId: string;
  toolName: string;
  argsSha256: string;
  outputSha256: string;
  prevReceiptHash: string;        // Hash-chained ledger
  status: 'OK' | 'BLOCKED' | 'FAILED' | 'HEALED';
  attempts: number;               // 1..3 (self-healing retry count)
  timestampUtc: string;
}

export interface FraymusSkill<TInput = unknown, TOutput = unknown> {
  name: string;                   // e.g. "sandbox_exec.run_python"
  namespace: string;              // e.g. "sandbox_exec"
  description: string;
  requiredScopes: PermissionScope[];
  inputSchema: Record<string, unknown>; // JSON Schema for OpenAI / MCP tool-calling
  execute: (input: TInput, ctx: { grant: PermissionGrant; signal: AbortSignal }) => Promise<TOutput>;
}
