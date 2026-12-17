import fs from 'node:fs';
import path from 'node:path';

export class McpBridge {
  constructor(options = {}) {
    this.workspaceRoot = options.workspaceRoot || process.cwd();
    this.registeredServers = new Map();
    this.discoveredToolCount = 0;
  }

  /**
   * Load MCP configuration from .mcp.json or custom path
   */
  loadConfig(configPath) {
    const targetPath = configPath || path.join(this.workspaceRoot, '.mcp.json');
    if (fs.existsSync(targetPath)) {
      try {
        const raw = fs.readFileSync(targetPath, 'utf8');
        return JSON.parse(raw);
      } catch (err) {
        console.warn(`[MCP-BRIDGE] Failed to parse ${targetPath}: ${err.message}`);
      }
    }
    return { mcpServers: {} };
  }

  /**
   * Register an in-memory or discovered MCP server configuration
   */
  registerServer(serverName, config) {
    this.registeredServers.set(serverName, config);
  }

  /**
   * Discover and mount all MCP tools into the ToolDispatcher with SVA Gate enforcement
   */
  mountAll(dispatcher, customConfig) {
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
          execute: async (input, ctx) => {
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

  getRegisteredServers() {
    const out = {};
    for (const [k, v] of this.registeredServers.entries()) {
      out[k] = v;
    }
    return out;
  }

  getToolCount() {
    return this.discoveredToolCount;
  }
}
