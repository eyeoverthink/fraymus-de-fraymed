import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { EventEmitter } from 'node:events';
import type { PermissionGrant, PermissionScope, ToolReceipt, FraymusSkill } from '../../packages/shared/skill-contract.ts';

export class ToolDispatcher extends EventEmitter {
  private skills: Map<string, FraymusSkill> = new Map();
  private receipts: ToolReceipt[] = [];
  private lastReceiptHash: string = 'sha256:' + '0'.repeat(64);
  private recentFailures: Map<string, { toolName: string; argsHash: string; count: number }> = new Map();
  private ledgerPath: string;

  constructor(options: { ledgerPath?: string } = {}) {
    super();
    this.ledgerPath = options.ledgerPath || path.resolve(process.cwd(), 'data', 'receipts', 'tool_receipts.jsonl');
    this.initLedger();
  }

  private initLedger(): void {
    try {
      const dir = path.dirname(this.ledgerPath);
      if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
      }
      if (fs.existsSync(this.ledgerPath)) {
        const lines = fs.readFileSync(this.ledgerPath, 'utf-8').split('\n').filter(Boolean);
        for (const line of lines) {
          try {
            const r: ToolReceipt = JSON.parse(line);
            this.receipts.push(r);
            this.lastReceiptHash = ToolDispatcher.computeReceiptHash(r);
          } catch {
            // skip malformed entries
          }
        }
      }
    } catch (e) {
      console.error('[ToolDispatcher] Ledger init error:', e);
    }
  }

  public registerSkill(skill: FraymusSkill): void {
    this.skills.set(skill.name, skill);
  }

  public getSkill(name: string): FraymusSkill | undefined {
    return this.skills.get(name);
  }

  public getAllSkills(): FraymusSkill[] {
    return Array.from(this.skills.values());
  }

  public static sha256Hex(data: string | object): string {
    const raw = typeof data === 'string' ? data : JSON.stringify(data);
    const hash = crypto.createHash('sha256').update(raw).digest('hex');
    return 'sha256:' + hash;
  }

  public static computeReceiptHash(receipt: ToolReceipt): string {
    const canonical = [
      receipt.receiptId,
      receipt.correlationId,
      receipt.toolName,
      receipt.argsSha256,
      receipt.outputSha256,
      receipt.prevReceiptHash,
      receipt.status,
      receipt.attempts,
      receipt.timestampUtc
    ].join('|');
    return ToolDispatcher.sha256Hex(canonical);
  }

  public static verifyReceipt(receipt: ToolReceipt & { receiptHash?: string }): boolean {
    if (!receipt.receiptHash) return false;
    return receipt.receiptHash === ToolDispatcher.computeReceiptHash(receipt);
  }

  public static verifyChain(receipts: (ToolReceipt & { receiptHash?: string })[]): boolean {
    let expectedPrev = 'sha256:' + '0'.repeat(64);
    for (const r of receipts) {
      if (r.prevReceiptHash !== expectedPrev) return false;
      if (!ToolDispatcher.verifyReceipt(r)) return false;
      expectedPrev = r.receiptHash!;
    }
    return true;
  }

  private appendReceipt(receipt: ToolReceipt): ToolReceipt & { receiptHash: string } {
    const receiptHash = ToolDispatcher.computeReceiptHash(receipt);
    const sealed = { ...receipt, receiptHash };
    this.lastReceiptHash = receiptHash;
    this.receipts.push(sealed);

    try {
      fs.appendFileSync(this.ledgerPath, JSON.stringify(sealed) + '\n', 'utf-8');
    } catch (e) {
      console.error('[ToolDispatcher] Failed to write receipt to ledger:', e);
    }

    this.emit('receipt', sealed);
    return sealed;
  }

  public async dispatch<TInput = unknown, TOutput = unknown>(
    toolName: string,
    args: TInput,
    grant: PermissionGrant,
    correlationId: string = crypto.randomUUID()
  ): Promise<{ result?: TOutput; receipt: ToolReceipt & { receiptHash: string }; error?: string; status: 'OK' | 'BLOCKED' | 'FAILED' | 'HEALED' }> {
    const receiptId = `rcpt-${Date.now()}-${crypto.randomBytes(4).toString('hex')}`;
    const timestampUtc = new Date().toISOString();
    const argsSha256 = ToolDispatcher.sha256Hex(args as unknown as object);
    const prevReceiptHash = this.lastReceiptHash;

    // 1. Verify Handoff Signature
    if (!grant || !grant.signature || typeof grant.signature !== 'string' || grant.signature.trim() === '' || grant.signature === 'UNSIGNED') {
      const blockedReceipt = this.appendReceipt({
        receiptId,
        correlationId,
        toolName,
        argsSha256,
        outputSha256: ToolDispatcher.sha256Hex({ error: 'Permission Denied: Unsigned handoff token' }),
        prevReceiptHash,
        status: 'BLOCKED',
        attempts: 1,
        timestampUtc
      });
      return {
        error: 'Permission Denied: Unsigned handoff token rejected',
        receipt: blockedReceipt,
        status: 'BLOCKED'
      };
    }

    // 2. Resolve Skill
    const skill = this.skills.get(toolName);
    if (!skill) {
      const blockedReceipt = this.appendReceipt({
        receiptId,
        correlationId,
        toolName,
        argsSha256,
        outputSha256: ToolDispatcher.sha256Hex({ error: `Tool not found: ${toolName}` }),
        prevReceiptHash,
        status: 'BLOCKED',
        attempts: 1,
        timestampUtc
      });
      return {
        error: `Tool not found: ${toolName}`,
        receipt: blockedReceipt,
        status: 'BLOCKED'
      };
    }

    // 3. Verify Required Permission Scopes
    const missingScopes = skill.requiredScopes.filter(s => !grant.scopes.includes(s));
    if (missingScopes.length > 0) {
      const blockedReceipt = this.appendReceipt({
        receiptId,
        correlationId,
        toolName,
        argsSha256,
        outputSha256: ToolDispatcher.sha256Hex({ error: `Missing required scopes: ${missingScopes.join(', ')}` }),
        prevReceiptHash,
        status: 'BLOCKED',
        attempts: 1,
        timestampUtc
      });
      return {
        error: `Permission Denied: Missing required scopes [${missingScopes.join(', ')}]`,
        receipt: blockedReceipt,
        status: 'BLOCKED'
      };
    }

    // 4. Dedup Guard
    const dedupKey = `${grant.sessionId || 'global'}:${toolName}:${argsSha256}`;
    const failureRecord = this.recentFailures.get(dedupKey);
    if (failureRecord && failureRecord.count >= 2) {
      const dedupReceipt = this.appendReceipt({
        receiptId,
        correlationId,
        toolName,
        argsSha256,
        outputSha256: ToolDispatcher.sha256Hex({ error: 'Short-circuited by Dedup Guard: repeated failing tool call' }),
        prevReceiptHash,
        status: 'BLOCKED',
        attempts: 1,
        timestampUtc
      });
      return {
        error: 'Dedup Guard: Identical failing call occurred repeatedly in recent turns',
        receipt: dedupReceipt,
        status: 'BLOCKED'
      };
    }

    // 5. Execute with Self-Healing Loop (Max 3 attempts)
    let currentInput: any = typeof args === 'object' && args !== null ? { ...args } : args;
    let attempts = 0;
    let lastError: any = null;
    let healed = false;
    let result: TOutput | undefined;

    while (attempts < 3) {
      attempts++;
      try {
        const controller = new AbortController();
        result = await skill.execute(currentInput, { grant, signal: controller.signal }) as TOutput;
        // Successful execution clears dedup count
        this.recentFailures.delete(dedupKey);
        break;
      } catch (err: any) {
        lastError = err;
        if (attempts < 3) {
          const repaired = this.repairInput(toolName, currentInput, err);
          if (repaired.repaired) {
            currentInput = repaired.input;
            healed = true;
            continue;
          }
        }
      }
    }

    if (result !== undefined && lastError === null) {
      const finalStatus = healed ? 'HEALED' : 'OK';
      const outputSha256 = ToolDispatcher.sha256Hex(result as unknown as object);
      const receipt = this.appendReceipt({
        receiptId,
        correlationId,
        toolName,
        argsSha256,
        outputSha256,
        prevReceiptHash,
        status: finalStatus,
        attempts,
        timestampUtc
      });
      return { result, receipt, status: finalStatus };
    }

    // If failed after 3 attempts or unrepairable error
    const count = (failureRecord ? failureRecord.count : 0) + 1;
    this.recentFailures.set(dedupKey, { toolName, argsHash: argsSha256, count });

    const errorMsg = lastError?.message || String(lastError || 'Execution failed');
    const outputSha256 = ToolDispatcher.sha256Hex({ error: errorMsg, attempts });
    const receipt = this.appendReceipt({
      receiptId,
      correlationId,
      toolName,
      argsSha256,
      outputSha256,
      prevReceiptHash,
      status: 'FAILED',
      attempts,
      timestampUtc
    });

    return { error: errorMsg, receipt, status: 'FAILED' };
  }

  private repairInput(toolName: string, input: any, error: any): { repaired: boolean; input: any } {
    if (!input || typeof input !== 'object') return { repaired: false, input };

    let repaired = false;
    const cloned = { ...input };

    // Strip XML leakage if code or prompt is wrapped in <tool_call> or similar tags
    for (const key of ['code', 'prompt', 'topic', 'query']) {
      if (typeof cloned[key] === 'string') {
        const orig = cloned[key];
        const stripped = orig
          .replace(/<tool_call>[\s\S]*?<\/tool_call>/gi, '')
          .replace(/<\/?(?:tool_call|function_call|execute_code)[^>]*>/gi, '')
          .trim();
        if (stripped !== orig) {
          cloned[key] = stripped;
          repaired = true;
        }
      }
    }

    // Handle python/bash syntax healing
    if (cloned.code && typeof cloned.code === 'string') {
      let code = cloned.code;
      // Strip markdown code fences if erroneously present
      if (code.startsWith('```') || code.includes('```')) {
        code = code.replace(/```(?:python|bash|sh|json)?\n?/gi, '').replace(/```$/gi, '').trim();
        repaired = true;
      }
      // Balance unclosed brackets
      const openBrackets = (code.match(/\[/g) || []).length;
      const closeBrackets = (code.match(/\]/g) || []).length;
      if (openBrackets > closeBrackets) {
        code = code + '\n' + ']'.repeat(openBrackets - closeBrackets);
        repaired = true;
      }
      const openParens = (code.match(/\(/g) || []).length;
      const closeParens = (code.match(/\)/g) || []).length;
      if (openParens > closeParens) {
        code = code + '\n' + ')'.repeat(openParens - closeParens);
        repaired = true;
      }
      cloned.code = code;
    }

    return { repaired, input: cloned };
  }

  public getReceipts(): (ToolReceipt & { receiptHash: string })[] {
    return [...this.receipts];
  }

  public clearRecentFailures(): void {
    this.recentFailures.clear();
  }
}
