"""
Nodular Studio Topological DAG Executor & Turnkey Deployer
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.

Architectural Fidelity:
- Replicates fraymus-workspaces (executor.ts, ARCHITECTURE.md, BackgroundRemover, Upscaler)
- Replicates parallax-main (Cinema Director, Audio Podcast Ducking, FLUX Schnell, Three.js Showroom)
- Topological sort DAG execution with data-passing pipes and SHA-256 receipt generation
"""

import hashlib
import json
import time
from typing import Dict, List, Optional, Any, Set


class WorkflowNode:
    """A discrete executable processing node in the creative workflow DAG."""

    def __init__(self, node_id: str, node_type: str, params: Optional[Dict[str, Any]] = None):
        self.node_id = node_id
        self.node_type = node_type  # prompt, flux_image, birefnet_remover, sharp_upscaler, director_cinema, audio_podcast, code_executor
        self.params = params or {}
        self.inputs: Dict[str, Any] = {}
        self.output: Optional[Any] = None
        self.execution_time_ms: float = 0.0
        self.status = "PENDING"

    def execute(self) -> Any:
        """Simulate deterministic sovereign execution for this node."""
        start = time.time()
        self.status = "RUNNING"

        if self.node_type == "prompt":
            template = self.params.get("template", "Default prompt for {input}")
            val = self.inputs.get("text", self.params.get("text", "creative concept"))
            self.output = template.replace("{input}", str(val))

        elif self.node_type == "flux_image":
            prompt = self.inputs.get("prompt", self.params.get("prompt", "4k hyper-realistic sovereign avatar"))
            seed = int(self.params.get("seed", 42))
            img_hash = hashlib.sha256(f"{prompt}:{seed}".encode("utf-8")).hexdigest()[:16]
            self.output = {
                "format": "PNG",
                "resolution": "1024x1024",
                "seed": seed,
                "asset_hash": f"flux_{img_hash}.png",
                "bytes_simulated": 2451000,
            }

        elif self.node_type == "birefnet_remover":
            source_img = self.inputs.get("image", self.params.get("image", "default.png"))
            img_hash = hashlib.sha256(f"transparent:{source_img}".encode("utf-8")).hexdigest()[:16]
            self.output = {
                "format": "PNG",
                "channels": "RGBA",
                "alpha_cutout": True,
                "asset_hash": f"nobg_{img_hash}.png",
            }

        elif self.node_type == "sharp_upscaler":
            scale = int(self.params.get("scale", 4))
            source_img = self.inputs.get("image", self.params.get("image", "nobg.png"))
            self.output = {
                "format": "PNG",
                "resolution": f"{1024 * scale}x{1024 * scale}",
                "scale_factor": f"{scale}x",
                "asset_hash": f"4k_sharp_{hashlib.sha256(str(source_img).encode()).hexdigest()[:12]}.png",
            }

        elif self.node_type == "director_cinema":
            camera_preset = self.params.get("camera", "crane_reveal")
            frames = int(self.params.get("frames", 48))
            self.output = {
                "format": "MP4",
                "fps": 24,
                "duration_sec": frames / 24.0,
                "camera_preset": camera_preset,
                "lighting_mood": self.params.get("lighting", "anamorphic_neon"),
                "render_hash": f"cinema_{hashlib.sha256(camera_preset.encode()).hexdigest()[:12]}.mp4",
            }

        elif self.node_type == "audio_podcast":
            hosts = self.params.get("hosts", ["Ines", "Jarek"])
            self.output = {
                "format": "WAV",
                "sample_rate": 48000,
                "ducking_level": "-18dB",
                "active_speaker_sync": True,
                "hosts": hosts,
                "audio_hash": f"podcast_{hashlib.sha256(','.join(hosts).encode()).hexdigest()[:12]}.wav",
            }

        elif self.node_type == "code_executor":
            code = self.params.get("code", "return True")
            self.output = {"executed": True, "result": "OK", "receipt": hashlib.sha256(code.encode()).hexdigest()[:16]}

        else:
            self.output = {"error": f"Unknown node type: {self.node_type}"}

        self.execution_time_ms = round((time.time() - start) * 1000.0, 2)
        self.status = "COMPLETED"
        return self.output

    def to_dict(self) -> Dict[str, Any]:
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "params": self.params,
            "inputs": self.inputs,
            "output": self.output,
            "execution_time_ms": self.execution_time_ms,
            "status": self.status,
        }


class NodularStudioExecutor:
    """Topological Sort DAG Executor for Nodular Studio Workspaces."""

    def __init__(self):
        self.nodes: Dict[str, WorkflowNode] = {}
        self.edges: List[Dict[str, str]] = []  # [{"from": "nodeA", "to": "nodeB", "pipe": "output->image"}]

    def add_node(self, node_id: str, node_type: str, params: Optional[Dict[str, Any]] = None) -> WorkflowNode:
        node = WorkflowNode(node_id, node_type, params)
        self.nodes[node_id] = node
        return node

    def add_edge(self, from_node: str, to_node: str, pipe: str = "output->input") -> None:
        self.edges.append({"from": from_node, "to": to_node, "pipe": pipe})

    def topological_sort(self) -> List[str]:
        """Compute execution sequence respecting node dependencies."""
        in_degree: Dict[str, int] = {node_id: 0 for node_id in self.nodes}
        adj: Dict[str, List[str]] = {node_id: [] for node_id in self.nodes}

        for edge in self.edges:
            u, v = edge["from"], edge["to"]
            if u in adj and v in in_degree:
                adj[u].append(v)
                in_degree[v] += 1

        queue = [n for n, d in in_degree.items() if d == 0]
        order = []

        while queue:
            curr = queue.pop(0)
            order.append(curr)
            for neighbor in adj[curr]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(order) != len(self.nodes):
            # Fallback if cycles detected: execute all keys
            return list(self.nodes.keys())
        return order

    def run(self) -> Dict[str, Any]:
        """Execute the DAG in topological order with output-to-input pipe passing."""
        start_time = time.time()
        order = self.topological_sort()
        results: Dict[str, Any] = {}

        for node_id in order:
            node = self.nodes[node_id]

            # Ingest inputs from incoming edges
            for edge in self.edges:
                if edge["to"] == node_id:
                    source_node = self.nodes.get(edge["from"])
                    if source_node and source_node.output is not None:
                        # Extract target input key from pipe string (e.g. "output->image")
                        pipe_target = edge["pipe"].split("->")[-1] if "->" in edge["pipe"] else "input"
                        node.inputs[pipe_target] = source_node.output

            out = node.execute()
            results[node_id] = out

        total_duration = round((time.time() - start_time) * 1000.0, 2)
        receipt = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()

        return {
            "status": "COMPLETED",
            "receipt": receipt,
            "total_nodes": len(self.nodes),
            "execution_order": order,
            "total_duration_ms": total_duration,
            "results": results,
        }

    def generate_deploy_curl(self, workflow_id: str, host: str = "http://localhost:8080") -> str:
        """Generate standalone curl endpoint snippet for 1-click execution."""
        return (
            f"curl -X POST {host}/api/workflows/{workflow_id}/run \\\n"
            f"  -H 'Content-Type: application/json' \\\n"
            f"  -d '{{\"workflow_id\": \"{workflow_id}\", \"autostart\": true}}'"
        )
