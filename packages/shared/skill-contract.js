/**
 * @typedef {'read' | 'write' | 'network' | 'exec' | 'browser' | 'gpu' | 'remote'} PermissionScope
 *
 * @typedef {Object} PermissionGrant
 * @property {string} sessionId
 * @property {PermissionScope[]} scopes
 * @property {boolean} sandboxEnabled
 * @property {string[]} allowedPaths
 * @property {string} signature
 *
 * @typedef {Object} ToolReceipt
 * @property {string} receiptId
 * @property {string} correlationId
 * @property {string} toolName
 * @property {string} argsSha256
 * @property {string} outputSha256
 * @property {string} prevReceiptHash
 * @property {'OK' | 'BLOCKED' | 'FAILED' | 'HEALED'} status
 * @property {number} attempts
 * @property {string} timestampUtc
 */

export const ALL_SCOPES = ['read', 'write', 'network', 'exec', 'browser', 'gpu', 'remote'];
