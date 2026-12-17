#!/usr/bin/env python3
"""
defraymed_bridge.py — DE-FRAYMED Sovereign Tool Maker Bridge for Fraynix Dreamer 120B.
Architect: Vaughn D. Scott / EYEOVERTHINK (US Reg #6098807)

Bridges the 51-component ECS architecture, 8 turnkey hackathon/business recipes,
and SovereignToolMaker into Fraynix Dreamer 120B's daemon, portal, and Tryme agent loop.

Commands:
  catalog                              - Output JSON of all 51 components across 10 tiers
  recipes                              - Output JSON of all 8 turnkey business recipes
  deploy <recipe_id> [options]         - Deploy turnkey business recipe and generate live artifacts
  synthesize "<prompt>" [options]      - Natural language prompt-to-app and business synthesis
  compose <tool_name> <components...>  - Forge a custom signed tool into tools/forged/
  export <target_id> [python|html]     - Export zero-dependency standalone library or HTML app
"""

import argparse
import hashlib
import json
import os
import sys
import time
from typing import Dict, List, Any, Optional

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(HOME, "tools")
LEDGER_PATH = os.path.join(HOME, "CognitiveEventLedger.jsonl")
FORGED_DIR = os.path.join(HOME, "tools", "forged")

# Ensure HOME and tools/ are accessible
if HOME not in sys.path:
    sys.path.insert(0, HOME)
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

try:
    import record as _record
except ImportError:
    _record = None

try:
    from keydir import read_hex_key
    import importlib.util
    v13_spec = importlib.util.spec_from_file_location("v13", os.path.join(TOOLS, "fraymus_v13.py"))
    v13 = importlib.util.module_from_spec(v13_spec)
    v13_spec.loader.exec_module(v13)
except Exception:
    v13 = None
    read_hex_key = None


def find_defraymed_root() -> str:
    """
    Locate DE-FRAYMED root directory.
    Defaults to in-repo ecs/ modules (reproducible across clean clones and CI).
    An external path is only used if explicitly opted into via DEFRAYMED_ROOT.
    """
    env_root = os.environ.get("DEFRAYMED_ROOT", "").strip()
    if env_root:
        candidate = os.path.abspath(env_root)
        if os.path.isdir(candidate) and os.path.exists(os.path.join(candidate, "ecs", "tool_maker.py")):
            return candidate
        raise FileNotFoundError(f"DEFRAYMED_ROOT was set to '{env_root}', but ecs/tool_maker.py was not found there.")

    # Default: in-repo ecs/ modules (standard reproducible path)
    if os.path.exists(os.path.join(HOME, "ecs", "tool_maker.py")):
        return os.path.abspath(HOME)

    # Optional vendored subfolder inside repo
    sub_root = os.path.join(HOME, "de-fraymed")
    if os.path.isdir(sub_root) and os.path.exists(os.path.join(sub_root, "ecs", "tool_maker.py")):
        return os.path.abspath(sub_root)

    raise FileNotFoundError("DE-FRAYMED ECS modules not found in repository ecs/ or via DEFRAYMED_ROOT.")


def load_defraymed():
    """Import de-fraymed ecs package cleanly."""
    defraymed_root = find_defraymed_root()
    saved_path = list(sys.path)
    try:
        if defraymed_root != HOME:
            # If external root specified via DEFRAYMED_ROOT, prioritize it and evict existing ecs
            clean_path = [defraymed_root] + [p for p in sys.path if p not in ('', os.getcwd(), os.path.join(HOME, 'ecs'))]
            sys.path = clean_path
            if 'ecs' in sys.modules:
                del sys.modules['ecs']
            for mod_name in list(sys.modules.keys()):
                if mod_name.startswith('ecs.'):
                    del sys.modules[mod_name]
        else:
            if HOME not in sys.path:
                sys.path.insert(0, HOME)

        import ecs.component_catalog as cc
        import ecs.solution_recipes as sr
        import ecs.tool_maker as tm
        import ecs.unified_engine as ue
        import ecs.component_synthesizer as cs
        import ecs.nodular_studio_executor as nse
        import ecs.dynamic_learning_quantum as dlq
        import ecs.discovery_copilot as dc

        return {
            "ComponentCatalog": cc.ComponentCatalog,
            "RecipeRegistry": sr.RecipeRegistry,
            "SolutionDeployer": sr.SolutionDeployer,
            "SovereignToolMaker": tm.SovereignToolMaker,
            "UnifiedFraymusMasterEngine": ue.UnifiedFraymusMasterEngine,
            "ComponentSynthesizer": cs.ComponentSynthesizer,
            "NodularStudioExecutor": nse.NodularStudioExecutor,
            "OuroborosQuantumBridge": dlq.OuroborosQuantumBridge,
            "ClientIntentClassifier": dc.ClientIntentClassifier,
            "PainGrounder": dc.PainGrounder,
            "DiscoveryBriefSynthesizer": dc.DiscoveryBriefSynthesizer,
            "VerticalPlaybookEngine": dc.VerticalPlaybookEngine,
            "AgentBlueprintGenerator": dc.AgentBlueprintGenerator,
            "ProposalGenerator": dc.ProposalGenerator,
            "ResearchCrawler": dc.ResearchCrawler,
        }
    finally:
        sys.path = saved_path


def log_to_ledger(event_type: str, detail: str, continuity: float = 0.7569):
    """Log an event to CognitiveEventLedger.jsonl."""
    try:
        entry = {
            "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "gen": 0,
            "type": event_type,
            "continuity": continuity,
            "detail": detail
        }
        with open(LEDGER_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception as e:
        sys.stderr.write(f"[WARN] Failed to write to ledger: {e}\n")


def sign_forged_tool(file_path: str) -> Optional[str]:
    """Sign a forged tool using dreamer's Ed25519 secret key."""
    if not v13 or not read_hex_key:
        return None
    try:
        secret = read_hex_key("secret")
        if not secret:
            return None
        data = open(file_path, "rb").read()
        sig = v13.sign(secret, data)
        sig_path = file_path + ".sig"
        with open(sig_path, "wb") as f:
            f.write(sig.hex().encode("utf-8"))
        return sig_path
    except Exception as e:
        sys.stderr.write(f"[WARN] Signing tool failed: {e}\n")
        return None


def cmd_catalog(args):
    """Output full 51-component catalog as JSON."""
    df = load_defraymed()
    cat = df["ComponentCatalog"]()
    data = cat.to_dict()
    print(json.dumps(data, indent=2))
    return 0


def cmd_recipes(args):
    """Output all 8 turnkey business recipes as JSON."""
    df = load_defraymed()
    registry = df["RecipeRegistry"]()
    recipes = []
    for r in registry.list_recipes():
        recipes.append({
            "recipe_id": r.recipe_id,
            "title": r.title,
            "tagline": r.tagline,
            "category": r.category,
            "devpost_hackathon_fit": r.devpost_hackathon_fit,
            "target_business_use_cases": r.target_business_use_cases,
            "required_bitmasks": r.required_bitmasks,
            "component_classes": [c.__name__ for c in r.component_classes],
            "description": r.description
        })
    out = {
        "total_recipes": len(recipes),
        "recipes": recipes
    }
    print(json.dumps(out, indent=2))
    return 0


def cmd_deploy(args):
    """Deploy a turnkey recipe and generate live business artifacts."""
    df = load_defraymed()
    maker = df["SovereignToolMaker"]()
    
    services = [s.strip() for s in args.services.split(",")] if args.services else ["Consulting", "System Implementation", "Sovereign Deployment"]
    params = {
        "business_name": args.name or "Sovereign Enterprise",
        "industry": args.industry or "Technology & Services",
        "services": services
    }
    
    res = maker.deploy_recipe(
        recipe_id=args.recipe_id,
        params=params
    )
    
    # Save artifacts to plans/ or specified output dir if requested
    out_dir = args.out or os.path.join(HOME, "plans")
    os.makedirs(out_dir, exist_ok=True)
    
    if args.save_artifacts:
        art = res.get("turnkey_artifacts", {})
        slug = (args.name or args.recipe_id).lower().replace(" ", "_")
        prefix = f"{int(time.time())}_{slug}"
        
        if "web_container" in art:
            wc_path = os.path.join(out_dir, f"{prefix}_app.html")
            with open(wc_path, "w", encoding="utf-8") as f:
                f.write(art["web_container"].get("index.html", ""))
            res["web_container_saved"] = wc_path
            
        if "voice_prompt" in art:
            vp_path = os.path.join(out_dir, f"{prefix}_voice.md")
            with open(vp_path, "w", encoding="utf-8") as f:
                f.write(art["voice_prompt"])
            res["voice_prompt_saved"] = vp_path

        if "vector_logo_svg" in art:
            logo_path = os.path.join(out_dir, f"{prefix}_logo.svg")
            with open(logo_path, "w", encoding="utf-8") as f:
                f.write(art["vector_logo_svg"])
            res["logo_saved"] = logo_path

    # Log to cognitive ledger
    detail_msg = f"Deployed {args.recipe_id} for {res.get('business_name')} ({res.get('industry')}) [Entity: {res.get('entity_id')}]"
    log_to_ledger("TOOL_MAKER_DEPLOY", detail_msg)
    if _record:
        try:
            _record.append("tryme", "toolmaker-deploy", {"recipe": args.recipe_id, "entity": res.get("entity_id")})
        except Exception:
            pass

    print(json.dumps(res, indent=2))
    return 0


def cmd_synthesize(args):
    """Synthesize an agentic tool or complete business from natural language prompt."""
    df = load_defraymed()
    maker = df["SovereignToolMaker"]()
    
    res = maker.synthesize_from_prompt(args.prompt)
    
    # Log to cognitive ledger
    detail_msg = f"Synthesized business from prompt: '{args.prompt}' -> Recipe: {res.get('recipe_id')} [Entity: {res.get('entity_id')}]"
    log_to_ledger("TOOL_MAKER_SYNTHESIS", detail_msg)
    if _record:
        try:
            _record.append("tryme", "toolmaker-synthesize", {"prompt": args.prompt, "recipe": res.get("recipe_id")})
        except Exception:
            pass

    print(json.dumps(res, indent=2))
    return 0


def cmd_compose(args):
    """Forge a new composite tool from component names and sign it."""
    df = load_defraymed()
    maker = df["SovereignToolMaker"]()
    
    desc = args.description or f"Custom forged tool composed of {', '.join(args.components)}"
    tool_res = maker.compose_custom_tool(
        tool_name=args.tool_name,
        description=desc,
        component_names=args.components
    )
    
    if not tool_res.get("success"):
        print(json.dumps(tool_res, indent=2))
        return 1

    tid = tool_res["tool_id"]
    lib_res = maker.export_standalone_lib(tid)
    code = lib_res.get("standalone_python_module", "# Empty library code")
    
    # Write to tools/forged/
    os.makedirs(FORGED_DIR, exist_ok=True)
    filename = f"{args.tool_name.lower().replace(' ', '_')}.py"
    file_path = os.path.join(FORGED_DIR, filename)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(code)
        
    sha256_hash = hashlib.sha256(code.encode("utf-8")).hexdigest()
    sig_path = sign_forged_tool(file_path)
    
    res = {
        "success": True,
        "tool_id": tid,
        "tool_name": tool_res["tool_name"],
        "composite_bitmask": tool_res["composite_bitmask"],
        "composite_bitmask_hex": tool_res["composite_bitmask_hex"],
        "file_path": file_path,
        "sha256": sha256_hash,
        "signature_path": sig_path,
        "signed": sig_path is not None,
        "components": tool_res["components_bound"]
    }
    
    log_to_ledger("TOOL_FORGED_BY_MAKER", f"Forged tool {tool_res['tool_name']} ({len(tool_res['components_bound'])} components) -> {filename}")
    if _record:
        try:
            _record.append("tryme", "toolmaker-forge", {"name": tool_res["tool_name"], "sha256": sha256_hash})
        except Exception:
            pass

    print(json.dumps(res, indent=2))
    return 0


def cmd_export(args):
    """Export zero-dependency standalone library or HTML app."""
    df = load_defraymed()
    maker = df["SovereignToolMaker"]()
    
    lib_res = maker.export_standalone_lib(args.target_id)
    if not lib_res.get("success"):
        print(json.dumps(lib_res, indent=2))
        return 1
        
    if args.format == "html":
        code = lib_res.get("standalone_html_bundle", "")
    else:
        code = lib_res.get("standalone_python_module", "")
        
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(code)
        print(json.dumps({"success": True, "saved_to": args.out, "bytes": len(code)}))
    else:
        print(code)
    return 0


def cmd_unified(args):
    """Execute end-to-end cognitive synthesis cycle on Unified Master Engine."""
    df = load_defraymed()
    engine = df["UnifiedFraymusMasterEngine"]()
    affect_ctx = {}
    if args.valence is not None:
        affect_ctx["perceived_user_valence"] = float(args.valence)
    if args.novelty is not None:
        affect_ctx["novelty"] = float(args.novelty)
        
    res = engine.process_intent(
        intent_text=args.intent,
        affect_context=affect_ctx,
        persona_name=args.persona,
        execute_studio_dag=not args.no_dag
    )
    log_to_ledger("UNIFIED_CYCLE_CONVERGED", f"Cycle {res['cycle']} persona={res['persona']['name']} receipt={res['event_receipt'][:12]}")
    print(json.dumps(res, indent=2))
    return 0


def cmd_synthesize_component(args):
    """Run the 5-stage Component Synthesizer loop (identify -> atomize -> compose -> forge -> mint)."""
    df = load_defraymed()
    synthesizer = df["ComponentSynthesizer"]()

    def parse_fields(raw: Optional[str], default_dict: Dict[str, str]) -> Dict[str, str]:
        if not raw:
            return default_dict
        res = {}
        for item in raw.split(","):
            if ":" in item:
                k, v = item.split(":", 1)
                res[k.strip()] = v.strip()
            else:
                res[item.strip()] = "float"
        return res

    in_f = parse_fields(args.input_fields, {"raw_signal": "float", "threshold": "float"})
    out_f = parse_fields(args.output_fields, {"calibrated_delta": "float", "confidence": "float"})

    rules = {}
    if args.rules:
        for r in args.rules.split(";"):
            if "->" in r:
                s, t = r.split("->", 1)
                rules[s.strip()] = t.strip()
    if not rules:
        in_keys = list(in_f.keys())
        out_keys = list(out_f.keys())
        for i in range(min(len(in_keys), len(out_keys))):
            rules[in_keys[i]] = out_keys[i]

    result = synthesizer.run_synthesis_loop(
        concept=args.concept,
        input_fields=in_f,
        output_fields=out_f,
        mapping_rules=rules,
    )

    log_to_ledger("COMPONENT_SYNTHESIS_MINTED", f"Tool {result.get('tool_id')} concept='{args.concept}' sha256={result.get('sha256', '')[:12]}")
    print(json.dumps(result, indent=2))
    return 0


def cmd_dag(args):
    """Execute Nodular Studio visual DAG or output 1-click curl deployer."""
    df = load_defraymed()
    executor = df["NodularStudioExecutor"]()

    if args.curl:
        curl_cmd = executor.generate_deploy_curl(
            workflow_id=args.endpoint or "studio_creative_pipeline",
            host="http://localhost:8080"
        )
        print(curl_cmd)
        return 0

    p = args.intent or "Soaring sovereign agent cinematic teaser"
    executor.add_node("prompt_1", "prompt", {"template": f"{p} - {{input}}", "text": "cinematic hyper-realism"})
    executor.add_node("image_gen", "flux_image", {"seed": 1337})
    executor.add_node("bg_cutout", "birefnet_remover", {})
    executor.add_node("upscale_4k", "sharp_upscaler", {"scale": 4})
    executor.add_node("cinema_rig", "director_cinema", {"camera": "cinematic_orbit", "fps": 24})
    executor.add_node("podcast_duck", "audio_podcast", {"hosts": ["Ines", "Jarek"]})

    executor.add_edge("prompt_1", "image_gen", "output->prompt")
    executor.add_edge("image_gen", "bg_cutout", "output->image")
    executor.add_edge("bg_cutout", "upscale_4k", "output->image")
    executor.add_edge("upscale_4k", "cinema_rig", "output->asset")
    executor.add_edge("cinema_rig", "podcast_duck", "output->video")

    result = executor.run()
    log_to_ledger("STUDIO_DAG_EXECUTED", f"Nodes={result.get('total_nodes')} duration_ms={result.get('total_duration_ms', 0):.2f}")
    print(json.dumps(result, indent=2))
    return 0


def cmd_quantum(args):
    """Run Ouroboros Quantum consensus annealing or inspect state tensor."""
    df = load_defraymed()
    bridge = df["OuroborosQuantumBridge"]()

    if args.propositions:
        raw_props = [p.strip() for p in args.propositions.split(";")]
        candidates = []
        for idx, p in enumerate(raw_props):
            candidates.append({
                "id": f"prop_{idx}",
                "text": p,
                "confidence": 0.8 + (0.05 * (idx % 3)),
                "uncertainty": 0.15 - (0.02 * (idx % 3))
            })
        result = bridge.quantum_annealing_consensus(candidates, temperature=1.0 / (args.beta or 1.0))
        log_to_ledger("QUANTUM_CONSENSUS_REACHED", f"E={result.get('energy')} coherence={result.get('coherence')}")
        print(json.dumps(result, indent=2))
        return 0

    if args.tensor_key and args.tensor_val is not None:
        thash = bridge.update_state_tensor(args.tensor_key, float(args.tensor_val))
        print(json.dumps({
            "updated_key": args.tensor_key,
            "value": float(args.tensor_val),
            "state_tensor_hash": thash,
            "state_tensor": bridge.state_tensor
        }, indent=2))
        return 0

    print(json.dumps({
        "port": bridge.port,
        "transport": bridge.transport,
        "state_tensor": bridge.state_tensor,
        "is_connected": bridge.is_connected
    }, indent=2))
    return 0


def cmd_portal(args):
    """Display portal path or launch local HTTP server."""
    defraymed_root = find_defraymed_root()
    portal_file = os.path.join(defraymed_root, "portal", "fraymus_os_one.html")
    if not os.path.exists(portal_file):
        print(f"Error: Portal file not found at {portal_file}")
        return 1
        
    if args.serve:
        import http.server
        import socketserver
        import webbrowser
        
        port = args.port or 8088
        os.chdir(os.path.dirname(portal_file))
        handler = http.server.SimpleHTTPRequestHandler
        print(f"Serving Fraymus OS One Studio at http://localhost:{port}/fraymus_os_one.html")
        if not args.no_open:
            webbrowser.open(f"http://localhost:{port}/fraymus_os_one.html")
        with socketserver.TCPServer(("", port), handler) as httpd:
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\nServer stopped.")
        return 0
        
    print(json.dumps({
        "portal_path": portal_file,
        "exists": True,
        "size_bytes": os.path.getsize(portal_file),
        "url": f"file:///{portal_file.replace(os.sep, '/')}"
    }, indent=2))
    return 0


def cmd_discovery(args):
    """Run sovereign Discovery Copilot B2B engine actions."""
    df = load_defraymed()
    action = args.action
    
    if action == "brief":
        inputs = [{"label": "Transcript", "text": args.transcript or "Client intake notes"}]
        res = df["DiscoveryBriefSynthesizer"].synthesize_brief(
            client_name=args.contact or "Client Lead",
            inputs=inputs,
            company=args.company or "Client Enterprise"
        )
        log_to_ledger("DISCOVERY_BRIEF_SYNTHESIZED", f"Company={res.get('company')} receipt={res.get('receipt', '')[:12]}")
        print(json.dumps(res, indent=2))
        return 0

    if action == "teardown":
        engine = df["VerticalPlaybookEngine"]()
        pb = engine.get_oakland_front_desk_playbook()
        findings = [
            {"id": "f1", "checkId": "C", "points": 2, "evidence": "Public review: '35 unanswered calls during lunch rush.'", "sourceUrl": "https://yelp.com"},
            {"id": "f2", "checkId": "B", "points": 2, "evidence": "No online booking path on mobile site.", "sourceUrl": "https://sample.com"},
            {"id": "f3", "checkId": "L", "points": 1, "evidence": "Google listing hours conflict with actual office schedule.", "sourceUrl": "https://google.com"},
        ]
        score_res = engine.score_findings(pb["leakChecks"], pb["rubric"], findings)
        placeholders = {
            "business_name": args.company or "Oakland Dental",
            "score": f"{score_res['score']}/{score_res['max_score']} ({score_res['tier']})",
            "address": "123 Broadway, Oakland, CA",
            "phone": "(510) 555-0192",
            "leak_1": findings[0]["evidence"],
            "leak_1_source": findings[0]["sourceUrl"],
            "leak_2": findings[1]["evidence"],
            "leak_2_source": findings[1]["sourceUrl"],
            "leak_3": findings[2]["evidence"],
            "leak_3_source": findings[2]["sourceUrl"],
            "offer_name": pb["offer"]["name"],
            "first_clients_price": f"${pb['offer']['firstClientsPrice']}",
            "regular_price": f"${pb['offer']['regularPrice']}",
            "duration_days": str(pb["offer"]["durationDays"]),
            "included_short": ", ".join(pb["offer"]["included"][:3]),
            "ongoing_cost": pb["offer"]["ongoingCost"],
        }
        script = engine.render_teardown(pb["teardownTemplate"], placeholders)
        out = {
            "company": args.company or "Oakland Dental",
            "score_result": score_res,
            "teardown_script": script
        }
        log_to_ledger("PLAYBOOK_TEARDOWN_SCORED", f"Company={args.company} score={score_res['score']}/{score_res['max_score']}")
        print(json.dumps(out, indent=2))
        return 0

    if action == "blueprint":
        inputs = [{"label": "Intake", "text": args.transcript or f"Agentic build for {args.company}"}]
        brief = df["DiscoveryBriefSynthesizer"].synthesize_brief(
            client_name=args.contact or "Client Lead",
            inputs=inputs,
            company=args.company or "Client Enterprise"
        )
        blueprints = df["AgentBlueprintGenerator"].blueprints_for_brief(brief)
        out = {
            "company": brief["company"],
            "blueprints": blueprints,
            "sample_yaml": df["AgentBlueprintGenerator"].render_yaml(blueprints[0]) if blueprints else "",
            "sample_markdown": df["AgentBlueprintGenerator"].render_markdown(blueprints[0]) if blueprints else "",
        }
        log_to_ledger("AGENT_BLUEPRINT_FORGED", f"Company={brief['company']} count={len(blueprints)}")
        print(json.dumps(out, indent=2))
        return 0

    if action == "proposal":
        inputs = [{"label": "Intake", "text": args.transcript or f"Deploy autonomous front desk for {args.company}"}]
        brief = df["DiscoveryBriefSynthesizer"].synthesize_brief(
            client_name=args.contact or "Client Lead",
            inputs=inputs,
            company=args.company or "Client Enterprise"
        )
        prop = df["ProposalGenerator"].draft_proposal(brief)
        prop_md = df["ProposalGenerator"].render_markdown(prop)
        out = {
            "proposal": prop,
            "markdown": prop_md
        }
        log_to_ledger("PROPOSAL_SOW_DRAFTED", f"Company={brief['company']} title={prop['title']}")
        print(json.dumps(out, indent=2))
        return 0

    print(json.dumps({"error": f"Unknown discovery action: {action}"}))
    return 1


def cmd_dispatch(args):
    """Dynamically dispatch a prompt to Reflex (3B/8B) or Deliberate (120B/Grok) tier."""
    try:
        from ecs.model_tier_dispatcher import ModelTierDispatcher
        dispatcher = ModelTierDispatcher()
    except Exception:
        df = load_defraymed()
        dispatcher = df["ModelTierDispatcher"]()

    if args.action == "classify":
        tier, reason = dispatcher.classify_intent(args.prompt, intent=args.intent, force_tier=args.force_tier)
        tokens = dispatcher.estimate_tokens(args.prompt)
        res = {
            "tier": tier.value,
            "reason": reason,
            "estimated_tokens": tokens,
            "prompt": args.prompt
        }
    elif args.action == "envelope":
        env = dispatcher.create_envelope(
            prompt=args.prompt,
            intent=args.intent,
            deadline_ms=args.deadline_ms,
            priority=args.priority,
            force_tier=args.force_tier
        )
        res = env.to_dict()
    else:
        disp_res = dispatcher.dispatch(
            prompt=args.prompt,
            intent=args.intent,
            deadline_ms=args.deadline_ms,
            priority=args.priority,
            force_tier=args.force_tier,
            mock_response=args.mock_response
        )
        res = disp_res.to_dict()
        log_to_ledger("MODEL_TIER_DISPATCH", f"tier={disp_res.tier} model={disp_res.model_used} latency={disp_res.latency_ms:.1f}ms receipt={disp_res.receipt_hash[:12]}")
        if _record:
            try:
                _record.append("tryme", "model-dispatch", {"tier": disp_res.tier, "model": disp_res.model_used, "receipt": disp_res.receipt_hash})
            except Exception:
                pass

    print(json.dumps(res, indent=2))
    return 0


def main():
    parser = argparse.ArgumentParser(description="DE-FRAYMED Sovereign Tool Maker Bridge for Fraynix Dreamer 120B")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # dispatch
    p_disp = subparsers.add_parser("dispatch", help="Dynamic model tier dispatch (Reflex 3B/8B vs Deliberate 120B/Grok)")
    p_disp.add_argument("prompt", help="Prompt text to route or dispatch")
    p_disp.add_argument("--action", choices=["dispatch", "classify", "envelope"], default="dispatch", help="Action to perform")
    p_disp.add_argument("--intent", default=None, help="Explicit intent (e.g. heartbeat, architecture_synthesis)")
    p_disp.add_argument("--force-tier", choices=["REFLEX", "DELIBERATE", "reflex", "deliberate"], default=None, help="Force tier override")
    p_disp.add_argument("--deadline-ms", type=float, default=160.0, help="Maximum latency budget in milliseconds")
    p_disp.add_argument("--priority", choices=["LOW", "NORMAL", "HIGH", "CRITICAL"], default="NORMAL", help="Priority level")
    p_disp.add_argument("--mock-response", default=None, help="Optional mock response")
    p_disp.set_defaults(func=cmd_dispatch)

    # catalog
    p_cat = subparsers.add_parser("catalog", help="List all 51 components across 10 tiers")
    p_cat.set_defaults(func=cmd_catalog)

    # recipes
    p_rec = subparsers.add_parser("recipes", help="List all 8 turnkey business recipes")
    p_rec.set_defaults(func=cmd_recipes)

    # deploy
    p_dep = subparsers.add_parser("deploy", help="Deploy turnkey business recipe")
    p_dep.add_argument("recipe_id", help="Recipe ID (e.g. turnkey_business_box, empathic_receptionist)")
    p_dep.add_argument("--name", default="Dr. Smith Dental Clinic", help="Business name")
    p_dep.add_argument("--industry", default="Healthcare & Dentistry", help="Industry")
    p_dep.add_argument("--services", default=None, help="Comma-separated list of services")
    p_dep.add_argument("--out", default=None, help="Output directory for generated files")
    p_dep.add_argument("--save-artifacts", action="store_true", default=True, help="Save generated HTML/SVG/MD files")
    p_dep.set_defaults(func=cmd_deploy)

    # synthesize
    p_syn = subparsers.add_parser("synthesize", help="Synthesize business from natural language prompt")
    p_syn.add_argument("prompt", help="Natural language prompt")
    p_syn.set_defaults(func=cmd_synthesize)

    # compose
    p_comp = subparsers.add_parser("compose", help="Compose and forge a new tool from component names")
    p_comp.add_argument("tool_name", help="Name of custom tool")
    p_comp.add_argument("components", nargs="+", help="Component class names (e.g. MicroEmotionComponent)")
    p_comp.add_argument("--description", default="", help="Description")
    p_comp.set_defaults(func=cmd_compose)

    # export
    p_exp = subparsers.add_parser("export", help="Export standalone zero-dependency library or app")
    p_exp.add_argument("target_id", help="Recipe ID or tool ID")
    p_exp.add_argument("format", choices=["python", "html"], default="python", nargs="?", help="Format")
    p_exp.add_argument("--out", default=None, help="File path to save output")
    p_exp.set_defaults(func=cmd_export)

    # unified
    p_uni = subparsers.add_parser("unified", help="Run end-to-end cognitive synthesis cycle on Unified Master Engine")
    p_uni.add_argument("intent", help="User intent or creative prompt")
    p_uni.add_argument("--persona", default="Ines Halden", help="Active persona name")
    p_uni.add_argument("--valence", type=float, default=None, help="Perceived user valence (-1.0 to 1.0)")
    p_uni.add_argument("--novelty", type=float, default=None, help="Novelty score (0.0 to 1.0)")
    p_uni.add_argument("--no-dag", action="store_true", help="Skip studio DAG execution")
    p_uni.set_defaults(func=cmd_unified)

    # synthesize-component
    p_sync = subparsers.add_parser("synthesize-component", help="Run 5-stage Component Synthesizer loop")
    p_sync.add_argument("concept", help="High-level concept or description of component to synthesize")
    p_sync.add_argument("--input-fields", default=None, help="Comma-separated input field names")
    p_sync.add_argument("--output-fields", default=None, help="Comma-separated output field names")
    p_sync.add_argument("--rules", default=None, help="Semicolon-separated transformation rules")
    p_sync.set_defaults(func=cmd_synthesize_component)

    # dag
    p_dag = subparsers.add_parser("dag", help="Execute Nodular Studio DAG or generate 1-click curl deployer")
    p_dag.add_argument("--intent", default=None, help="Initial payload intent string")
    p_dag.add_argument("--curl", action="store_true", help="Output 1-click curl deployer script")
    p_dag.add_argument("--endpoint", default="/api/studio/deploy_dag", help="Target endpoint for curl deployer")
    p_dag.set_defaults(func=cmd_dag)

    # quantum
    p_qua = subparsers.add_parser("quantum", help="Ouroboros quantum annealing consensus or state tensor telemetry")
    p_qua.add_argument("--propositions", default=None, help="Semicolon-separated candidate propositions")
    p_qua.add_argument("--beta", type=float, default=1.2, help="Inverse annealing temperature")
    p_qua.add_argument("--tensor-key", default=None, help="Key in 12-channel state tensor to update")
    p_qua.add_argument("--tensor-val", type=float, default=None, help="Value for tensor key")
    p_qua.set_defaults(func=cmd_quantum)

    # portal
    p_por = subparsers.add_parser("portal", help="Fraymus OS One Studio HTML portal launcher")
    p_por.add_argument("--serve", action="store_true", help="Serve portal over local HTTP server")
    p_por.add_argument("--port", type=int, default=8088, help="Port to serve on (default: 8088)")
    p_por.add_argument("--no-open", action="store_true", help="Do not automatically launch web browser")
    p_por.set_defaults(func=cmd_portal)

    # discovery
    p_disc = subparsers.add_parser("discovery", help="Discovery Copilot B2B agency foundry engine")
    p_disc.add_argument("action", choices=["brief", "teardown", "blueprint", "proposal"], help="Discovery action to run")
    p_disc.add_argument("--company", default="Oakland Dental Practice", help="Target client company name")
    p_disc.add_argument("--contact", default="Dr. Vance", help="Primary client contact name")
    p_disc.add_argument("--transcript", default=None, help="Raw intake transcript or discovery conversation text")
    p_disc.set_defaults(func=cmd_discovery)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main() or 0)
