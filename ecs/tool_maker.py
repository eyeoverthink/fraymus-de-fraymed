"""
DE-FRAYMED Sovereign Tool Maker & Meta-Tooling Engine
Dependency-free engine giving agents and founders "the tools to make tools."
Enables dynamic component mixing, natural language business synthesis,
and standalone zero-dependency library export.
"""

from dataclasses import dataclass, field
import json
import time
import hashlib
import re
from typing import Dict, List, Any, Optional, Type, Set
from .core import Entity, EntityManager
from .components import *
from .component_catalog import ComponentCatalog, ComponentMetadata
from .solution_recipes import RecipeRegistry, SolutionDeployer, SolutionRecipe


@dataclass
class CustomToolDefinition:
    tool_id: str
    name: str
    description: str
    composite_bitmask: int
    component_names: List[str]
    pipeline_steps: List[Dict[str, Any]]
    created_at: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "tool_id": self.tool_id,
            "name": self.name,
            "description": self.description,
            "composite_bitmask": self.composite_bitmask,
            "composite_bitmask_hex": hex(self.composite_bitmask),
            "component_names": self.component_names,
            "pipeline_steps": self.pipeline_steps,
            "created_at": self.created_at,
        }


class SovereignToolMaker:
    """
    The Meta-Tooling Engine of DE-FRAYMED.
    Mixes and matches all 51 ECS components into customized, dependency-free tools and turnkey businesses.
    """

    def __init__(self, em: Optional[EntityManager] = None):
        self.em = em or EntityManager()
        self.catalog = ComponentCatalog()
        self.recipes = RecipeRegistry()
        self.deployer = SolutionDeployer(self.em, self.recipes)
        self.custom_tools: Dict[str, CustomToolDefinition] = {}

    # ─── 1. Component Introspection & Catalog ───

    def get_catalog(self) -> Dict[str, Any]:
        """Returns the full 51-component architectural matrix."""
        return self.catalog.to_dict()

    def get_component_info(self, name_or_bitmask: Any) -> Optional[Dict[str, Any]]:
        meta: Optional[ComponentMetadata] = None
        if isinstance(name_or_bitmask, int):
            meta = self.catalog.get_by_bitmask(name_or_bitmask)
        elif isinstance(name_or_bitmask, str):
            meta = self.catalog.get_by_name(name_or_bitmask)

        if not meta:
            return None

        return {
            "bitmask": meta.bitmask,
            "bitmask_hex": hex(meta.bitmask),
            "name": meta.name,
            "tier": meta.tier,
            "category": meta.category,
            "description": meta.description,
            "inputs": meta.inputs,
            "outputs": meta.outputs,
            "standalone_usage": meta.standalone_usage,
            "interoperability_hooks": meta.interoperability_hooks,
            "market_equivalents": meta.market_equivalents,
        }

    # ─── 2. Turnkey Recipe Deployment ───

    def list_recipes(self) -> Dict[str, Any]:
        """Lists all 8 pre-engineered turnkey business and hackathon recipes."""
        return self.recipes.to_dict()

    def deploy_recipe(self, recipe_id: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Deploys a pre-engineered turnkey business recipe into an active ECS entity."""
        return self.deployer.deploy(recipe_id, params)

    # ─── 3. Natural Language Business Prompt Synthesis ───

    def synthesize_from_business_prompt(self, prompt: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Takes a natural language client requirement (e.g. 'I need a dental clinic with a website,
        24/7 phone receptionist, appointment booking, and ad graphics') and dynamically:
        1. Resolves matching ECS components and recipes.
        2. Computes the composite bitmask.
        3. Deploys the turnkey system immediately.
        """
        p = params or {}
        p_lower = prompt.lower()

        # Keyword mapping to recipes
        if any(k in p_lower for k in ["turnkey", "enterprise", "business in a box", "instant business", "instant enterprise"]):
            recipe_id = "turnkey_business_in_a_box"
        elif any(k in p_lower for k in ["viral", "marketing", "ad campaign", "shorts", "reel", "post"]):
            recipe_id = "viral_marketing_agency"
        elif any(k in p_lower for k in ["voice", "phone", "call", "audio", "receptionist", "concierge"]):
            recipe_id = "empathic_voice_receptionist"
        elif any(k in p_lower for k in ["app", "software", "code", "dev", "ide", "mern", "webcontainer"]):
            recipe_id = "prompt_to_app_factory"
        elif any(k in p_lower for k in ["3d", "mesh", "print", "spatial", "splat", "product", "gcode"]):
            recipe_id = "spatial_3d_product_studio"
        elif any(k in p_lower for k in ["security", "vault", "steg", "secret", "covert", "air-gap", "crypto"]):
            recipe_id = "ghost_sentinel_vault"
        elif any(k in p_lower for k in ["research", "brain", "neuro", "longevity", "active inference", "falsifier"]):
            recipe_id = "epistemic_longevity_sentinel"
        elif any(k in p_lower for k in ["dag", "comfy", "node", "visual pipeline", "canvas"]):
            recipe_id = "comfy_visual_pipeline_builder"
        elif any(k in p_lower for k in ["business", "website", "clinic", "company", "agency", "store", "commerce", "fullstack"]):
            recipe_id = "turnkey_business_in_a_box"
        else:
            recipe_id = "turnkey_business_in_a_box"

        # Extract business name if present
        biz_name = p.get("business_name")
        if not biz_name:
            match = re.search(r"(?:called|named|for)\s+([A-Za-z0-9\.\s&]+?)(?:\s+(?:with|that|which|and)|[,;]|\s*\.\s*$|$)", prompt, re.IGNORECASE)
            if match:
                biz_name = match.group(1).strip()
            else:
                biz_name = "Sovereign Solution"
        p["business_name"] = biz_name

        deploy_res = self.deploy_recipe(recipe_id, p)
        deploy_res["synthesized_from_prompt"] = prompt
        deploy_res["matched_recipe"] = recipe_id
        return deploy_res

    def synthesize_from_prompt(self, prompt: str, target_environment: str = "web", params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Convenience alias for synthesize_from_business_prompt."""
        p = params or {}
        p["target_environment"] = target_environment
        return self.synthesize_from_business_prompt(prompt, p)

    # ─── 4. Dynamic Tool Composition (Mixing & Matching) ───

    def compose_custom_tool(
        self,
        tool_name: str,
        description: str,
        component_names: List[str],
        pipeline_steps: Optional[List[Dict[str, Any]]] = None,
        tool_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Allows agents and developers to mix and match any combination of the 51 components
        to forge a brand-new, reusable sovereign tool.
        """
        resolved_metas: List[ComponentMetadata] = []
        composite_bitmask = 0

        for name in component_names:
            meta = self.catalog.get_by_name(name)
            if not meta:
                return {"success": False, "error": f"Unknown component '{name}'"}
            resolved_metas.append(meta)
            composite_bitmask |= meta.bitmask

        tid = tool_id or f"tool_{tool_name.lower().replace(' ', '_')}_{int(time.time())}"
        definition = CustomToolDefinition(
            tool_id=tid,
            name=tool_name,
            description=description,
            composite_bitmask=composite_bitmask,
            component_names=[m.name for m in resolved_metas],
            pipeline_steps=pipeline_steps or []
        )
        self.custom_tools[tid] = definition

        # Create test instance in entity manager
        test_entity = self.em.create_entity(tid)
        for meta in resolved_metas:
            try:
                inst = meta.component_class()
            except TypeError:
                if meta.name == "IdentityComponent":
                    inst = meta.component_class(name=tool_name, slug=tid, archetype="CustomTool")
                elif meta.name == "PsychologicalComponent":
                    inst = meta.component_class(
                        genius="Synthesis", voice="Precise", hook="Instant Tooling",
                        secret="Offline", leak="Self-evident", contradiction="Sovereign yet universal"
                    )
                elif meta.name == "UserPersonaComponent":
                    inst = meta.component_class(
                        persona_id="test_persona", name="Tester", age=30,
                        generation="Millennial", role="Developer", primary_goal="Tool Creation",
                        test_scenario="Automation"
                    )
                else:
                    continue
            self.em.add_component(test_entity, inst)

        return {
            "success": True,
            "tool_id": tid,
            "tool_name": tool_name,
            "composite_bitmask": composite_bitmask,
            "composite_bitmask_hex": hex(composite_bitmask),
            "components_bound": [m.name for m in resolved_metas],
            "entity_id": str(test_entity.id),
            "description": description
        }

    # ─── 5. Zero-Dependency Standalone Library Export ───

    def export_standalone_lib(self, recipe_or_tool_id: str) -> Dict[str, Any]:
        """
        Generates clean, 100% dependency-free Python code and standalone HTML
        that can be shared, copied, or embedded in external applications without any pip installs.
        """
        recipe = self.recipes.get_recipe(recipe_or_tool_id)
        if recipe:
            component_names = [c.__name__ for c in recipe.component_classes]
            title = recipe.title
            desc = recipe.description
        elif recipe_or_tool_id in self.custom_tools:
            tool = self.custom_tools[recipe_or_tool_id]
            component_names = tool.component_names
            title = tool.name
            desc = tool.description
        else:
            return {"success": False, "error": f"ID '{recipe_or_tool_id}' not found in recipes or custom tools."}

        # Generate zero-dep pure Python template
        python_code = f'''"""
DE-FRAYMED Standalone Generated Library: {title}
Generated by SovereignToolMaker (100% Dependency-Free Pure Python 3)
Description: {desc}
"""

import time
import json
import hashlib

class Sovereign{recipe_or_tool_id.title().replace("_", "")}Engine:
    """Standalone runnable engine requiring zero external pip dependencies."""

    def __init__(self, name="{title}"):
        self.name = name
        self.created_at = time.time()
        self.active_components = {json.dumps(component_names, indent=8)}

    def execute(self, inputs=None):
        payload = inputs or {{}}
        timestamp = time.time()
        receipt_hash = hashlib.sha256(f"{{self.name}}_{{timestamp}}".encode()).hexdigest()
        
        return {{
            "status": "SUCCESS",
            "engine": self.name,
            "components": self.active_components,
            "inputs": payload,
            "receipt_hash": receipt_hash,
            "offline_quotient": 1.0,
            "cloud_fees_usd": 0.0
        }}

if __name__ == "__main__":
    engine = Sovereign{recipe_or_tool_id.title().replace("_", "")}Engine()
    result = engine.execute({{"action": "deploy"}})
    print(json.dumps(result, indent=2))
'''

        # Generate standalone HTML preview
        html_bundle = f'''<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>{title} · Standalone Sovereign Library</title>
  <style>
    body {{ background: #070a08; color: #e7eee8; font-family: monospace; padding: 24px; }}
    .card {{ background: #111813; border: 1px solid #1f3a28; border-radius: 8px; padding: 20px; max-width: 720px; margin: 0 auto; }}
    h1 {{ color: #3dff9a; margin-top: 0; }}
    .pill {{ background: #062214; color: #3dff9a; padding: 4px 8px; border-radius: 4px; font-size: 11px; }}
    pre {{ background: #080c09; padding: 12px; border-radius: 6px; overflow-x: auto; color: #a0c0b0; }}
  </style>
</head>
<body>
  <div class="card">
    <span class="pill">100% DEP-FREE SOVEREIGN LIB</span>
    <h1>◈ {title}</h1>
    <p>{desc}</p>
    <h3>Active Components:</h3>
    <ul>
''' + "\n".join([f"      <li><code>{c}</code></li>" for c in component_names]) + f'''
    </ul>
    <h3>Python Usage:</h3>
    <pre>from sovereign_lib import Sovereign{recipe_or_tool_id.title().replace("_", "")}Engine
engine = Sovereign{recipe_or_tool_id.title().replace("_", "")}Engine()
result = engine.execute()</pre>
  </div>
</body>
</html>'''

        return {
            "success": True,
            "id": recipe_or_tool_id,
            "title": title,
            "component_count": len(component_names),
            "standalone_python_module": python_code,
            "standalone_html_bundle": html_bundle
        }
