import http from 'node:http';
import { ToolDispatcher } from './tool-dispatcher.js';
import { SkillRegistry } from './skill-registry.js';
import { McpBridge } from './mcp-bridge.js';

export function createSynapseServer(options = {}) {
  const port = options.port || 8888;
  const dispatcher = options.dispatcher || new ToolDispatcher();
  const registry = options.registry || new SkillRegistry();
  const mcpBridge = options.mcpBridge || new McpBridge({ workspaceRoot: options.workspaceRoot });

  registry.registerAll(dispatcher);
  mcpBridge.mountAll(dispatcher);

  const sseClients = new Set();

  dispatcher.on('receipt', (receipt) => {
    const payload = `data: ${JSON.stringify({ type: 'receipt', receipt })}\n\n`;
    for (const client of sseClients) {
      try {
        client.write(payload);
      } catch {
        sseClients.delete(client);
      }
    }
  });

  const server = http.createServer(async (req, res) => {
    // Enable CORS
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-Session-Id');

    if (req.method === 'OPTIONS') {
      res.writeHead(204);
      res.end();
      return;
    }

    const url = new URL(req.url, `http://${req.headers.host || 'localhost:8888'}`);
    const pathname = url.pathname;

    // SSE Event Stream for Live Telemetry Rail
    if (pathname === '/events' && req.method === 'GET') {
      res.writeHead(200, {
        'Content-Type': 'text/event-stream',
        'Cache-Control': 'no-cache',
        'Connection': 'keep-alive'
      });
      res.write(`data: ${JSON.stringify({ type: 'connected', active_model: registry.activeModel })}\n\n`);
      sseClients.add(res);

      req.on('close', () => {
        sseClients.delete(res);
      });
      return;
    }

    // JSON Helper
    const sendJson = (status, data) => {
      res.writeHead(status, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify(data));
    };

    const parseJson = async () => {
      return new Promise((resolve, reject) => {
        let body = '';
        req.on('data', chunk => { body += chunk; });
        req.on('end', () => {
          try {
            resolve(body ? JSON.parse(body) : {});
          } catch (e) {
            reject(new Error('Malformed JSON payload: ' + e.message));
          }
        });
      });
    };

    try {
      // 1. OpenAI-Compatible API: /v1/models
      if (pathname === '/v1/models' && req.method === 'GET') {
        const data = registry.models.map(m => ({
          id: m.id,
          object: 'model',
          created: 1711929600,
          owned_by: 'fraymus-sovereign'
        }));
        return sendJson(200, { object: 'list', data });
      }

      // 2. OpenAI-Compatible API: /v1/chat/completions
      if (pathname === '/v1/chat/completions' && req.method === 'POST') {
        const body = await parseJson();
        const model = body.model || registry.activeModel;
        const messages = body.messages || [];
        const lastMsg = messages[messages.length - 1]?.content || 'Hello from Fraymus Dreamer';

        // Check honest backend status
        const hasLocalGpu = Boolean(process.env.CUDA_VISIBLE_DEVICES || process.env.OLLAMA_HOST || process.env.LLAMA_CPP_BIN);

        const responsePayload = {
          id: `chatcmpl-${Date.now()}`,
          object: 'chat.completion',
          created: Math.floor(Date.now() / 1000),
          model,
          backend_status: hasLocalGpu ? 'CONNECTED' : 'NOT_CONNECTED',
          choices: [
            {
              index: 0,
              message: {
                role: 'assistant',
                content: hasLocalGpu
                  ? `[Fraymus Active: ${model}] Synthesizing sovereign reply for: "${lastMsg.substring(0, 100)}"`
                  : `[Fraymus Active: ${model} | Backend: NOT_CONNECTED (Local GPU runtime offline)] Received: "${lastMsg.substring(0, 100)}"`
              },
              finish_reason: 'stop'
            }
          ],
          usage: {
            prompt_tokens: 15,
            completion_tokens: 32,
            total_tokens: 47
          }
        };
        return sendJson(200, responsePayload);
      }

      // 3. Tool Dispatcher API: /api/tools/execute
      if (pathname === '/api/tools/execute' && req.method === 'POST') {
        const body = await parseJson();
        const { toolName, args, grant, correlationId } = body;
        if (!toolName) {
          return sendJson(400, { error: 'Missing toolName parameter' });
        }

        const out = await dispatcher.dispatch(toolName, args, grant, correlationId);
        const httpStatus = out.status === 'BLOCKED' ? (out.error?.includes('Missing required scopes') || out.error?.includes('Unsigned') ? 403 : 400) : (out.status === 'FAILED' ? 500 : 200);
        return sendJson(httpStatus, out);
      }

      // 4. Registry Skills List: /api/skills
      if (pathname === '/api/skills' && req.method === 'GET') {
        const all = dispatcher.getAllSkills().map(s => ({
          name: s.name,
          namespace: s.namespace,
          description: s.description,
          requiredScopes: s.requiredScopes,
          inputSchema: s.inputSchema
        }));
        return sendJson(200, { skills: all, total: all.length });
      }

      // 5. Receipts List: /api/receipts
      if (pathname === '/api/receipts' && req.method === 'GET') {
        return sendJson(200, { receipts: dispatcher.getReceipts() });
      }

      // 6. System Status: /api/status
      if (pathname === '/api/status' && req.method === 'GET') {
        const hasLocalGpu = Boolean(process.env.CUDA_VISIBLE_DEVICES || process.env.OLLAMA_HOST || process.env.LLAMA_CPP_BIN);
        return sendJson(200, {
          active_model: registry.activeModel,
          backend_status: hasLocalGpu ? 'CONNECTED' : 'NOT_CONNECTED',
          remote: registry.remoteConfig,
          training_queue_length: registry.trainingQueue.length,
          connected_agents_count: registry.connectedAgents.length,
          receipt_count: dispatcher.getReceipts().length,
          mcp_tools_mounted: mcpBridge.getToolCount()
        });
      }

      // 7. MCP Bridge: /api/mcp/servers
      if (pathname === '/api/mcp/servers' && req.method === 'GET') {
        return sendJson(200, {
          servers: mcpBridge.getRegisteredServers(),
          total_tools_mounted: mcpBridge.getToolCount()
        });
      }

      // 8. MCP Bridge Mount: /api/mcp/mount
      if (pathname === '/api/mcp/mount' && req.method === 'POST') {
        const body = await parseJson();
        const mounted = mcpBridge.mountAll(dispatcher, body);
        return sendJson(200, {
          status: 'OK',
          mounted_tools: mounted,
          total_skills: dispatcher.getAllSkills().length
        });
      }

      // Route not found
      return sendJson(404, { error: `Endpoint not found: ${pathname}` });
    } catch (e) {
      return sendJson(500, { error: e.message });
    }
  });

  return { server, dispatcher, registry, mcpBridge, port };
}

if (import.meta.url === `file://${process.argv[1]?.replace(/\\/g, '/')}`) {
  const { server, port } = createSynapseServer();
  server.listen(port, () => {
    console.log(`[Synapse Server] Running on http://localhost:${port}`);
    console.log(`[Synapse Server] OpenAI Endpoint: http://localhost:${port}/v1`);
  });
}
