import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

export interface McpServerConfig {
  command?: string;
  args?: string[];
  env?: Record<string, string>;
  scopes?: ('read' | 'write' | 'network' | 'exec' | 'browser' | 'gpu' | 'remote')[];
  tools?: Array<{
    name: string;
    description: string;
    inputSchema?: Record<string, unknown>;
    requiredScopes?: ('read' | 'write' | 'network' | 'exec' | 'browser' | 'gpu' | 'remote')[];
    handler?: (args: Record<string, unknown>) => Promise<unknown>;
  }>;
}

export interface McpConfig {
  mcpServers: Record<string, McpServerConfig>;
}

export class McpBridge {
  private workspaceRoot: string;
  private registeredServers: Map<string, McpServerConfig> = new Map();
  private discoveredToolCount = 0;

  constructor(options: { workspaceRoot?: string } = {}) {
    this.workspaceRoot = options.workspaceRoot || process.cwd();
  }

  /**
   * Load MCP configuration from .mcp.json or custom path
   */
  loadConfig(configPath?: string): McpConfig {
    const targetPath = configPath || path.join(this.workspaceRoot, '.mcp.json');
    if (fs.existsSync(targetPath)) {
      try {
        const raw = fs.readFileSync(targetPath, 'utf8');
        return JSON.parse(raw);
      } catch (err: any) {
        console.warn(`[MCP-BRIDGE] Failed to parse ${targetPath}: ${err.message}`);
      }
    }
    return { mcpServers: {} };
  }

  /**
   * Register an in-memory or discovered MCP server configuration
   */
  registerServer(serverName: string, config: McpServerConfig) {
    this.registeredServers.set(serverName, config);
  }

  /**
   * Discover and mount all MCP tools into the ToolDispatcher with SVA Gate enforcement
   */
  mountAll(dispatcher: any, customConfig?: McpConfig): number {
    const config = customConfig || this.loadConfig();
    if (config.mcpServers) {
      for (const [name, serverConfig] of Object.entries(config.mcpServers)) {
        this.registerServer(name, serverConfig);
      }
    }

    this.discoveredToolCount = 0;

    for (const [serverName, serverConfig] of this.registeredServers.entries()) {
      const defaultScopes = serverConfig.scopes || ['exec'];
      const tools = serverConfig.tools || [];

      for (const tool of tools) {
        const fullSkillName = `mcp_${serverName}.${tool.name}`;
        const requiredScopes = tool.requiredScopes || defaultScopes;

        dispatcher.registerSkill({
          name: fullSkillName,
          namespace: `mcp_${serverName}`,
          description: `[MCP: ${serverName}] ${tool.description}`,
          requiredScopes,
          inputSchema: tool.inputSchema || { type: 'object', properties: {} },
          execute: async (input: any, ctx: any) => {
            // SVA Gate protection is enforced by dispatcher before execute is reached.
            if (tool.handler) {
              return await tool.handler(input);
            }
            // Default mock/json-rpc response for registered MCP tool
            return {
              mcp_server: serverName,
              tool: tool.name,
              received_input: input,
              status: 'OK',
              execution_mode: 'SVA_GATED_MCP_BRIDGE'
            };
          }
        });

        this.discoveredToolCount++;
      }
    }

    return this.discoveredToolCount;
  }

  getRegisteredServers(): Record<string, McpServerConfig> {
    const out: Record<string, McpServerConfig> = {};
    for (const [k, v] of this.registeredServers.entries()) {
      out[k] = v;
    }
    return out;
  }

  getToolCount(): number {
    return this.discoveredToolCount;
  }
}
