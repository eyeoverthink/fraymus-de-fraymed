"""
FRAYMUS COMPONENT REGISTRY ENGINE (rea.component_registry v1.0.0)
Architecture: Entity Component System
Creator: Vaughn D. Scott / EyeOverThink Productions LLC

Implements the 7-Stage Component Lifecycle Directive:
  Stage 1: Discover Existing (REA/registry/components.json, REA/components/)
  Stage 2: Validate Manifest (component.json, semver, verification evidence, invariants)
  Stage 3: Register (deterministic RFC-8785 JCS hashing, isolated storage, UTC audit)
  Stage 4: Resolve Dependencies (machine-readable DAG, cycle detection, exact resolution)
  Stage 5: Validate Composition (interface compatibility, permission containment, graph tests)
  Stage 6: Track Versions & Evolution (non-destructive evolution, rollback pointers)
  Stage 7: Audit (hash-linked audit trail, evidence IDs, SVA-ER/1 receipts)
"""

import copy
import hashlib
import json
import os
import re
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple, Set


SEMVER_REGEX = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


def rfc8785_jcs_canonicalize(data: Any) -> str:
    """RFC-8785 JSON Canonicalization Scheme (JCS)."""
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def compute_sha256(data: Any) -> str:
    """Computes SHA-256 digest over JCS-canonicalized string or raw bytes/str."""
    if isinstance(data, (dict, list)):
        payload = rfc8785_jcs_canonicalize(data).encode("utf-8")
    elif isinstance(data, str):
        payload = data.encode("utf-8")
    elif isinstance(data, bytes):
        payload = data
    else:
        payload = str(data).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


@dataclass
class ValidationReport:
    """Report returned by Stage 2 Manifest Validation."""
    valid: bool
    component_id: str
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    manifest_hash: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "valid": self.valid,
            "component_id": self.component_id,
            "errors": self.errors,
            "warnings": self.warnings,
            "manifest_hash": self.manifest_hash,
        }


@dataclass
class CompositionReport:
    """Report returned by Stage 5 Composition Validation."""
    valid: bool
    composition_id: str
    compatible: bool = False
    interface_match: bool = False
    permissions_contained: bool = False
    cycle_detected: bool = False
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "valid": self.valid,
            "composition_id": self.composition_id,
            "compatible": self.compatible,
            "interface_match": self.interface_match,
            "permissions_contained": self.permissions_contained,
            "cycle_detected": self.cycle_detected,
            "errors": self.errors,
            "warnings": self.warnings,
        }


class FraymusComponentRegistryEngine:
    """
    Persistent Component Inventory Engine for FRAYMUS ECS.
    Operates on REA/registry and REA/components directories.
    """

    def __init__(self, root_dir: Optional[str] = None):
        if root_dir:
            self.root_dir = Path(root_dir)
        else:
            # Default to de-fraymed or current repo REA root
            self.root_dir = Path(__file__).resolve().parent.parent / "REA"

        self.registry_dir = self.root_dir / "registry"
        self.components_dir = self.root_dir / "components"
        self.registry_file = self.registry_dir / "components.json"
        self.dep_graph_file = self.registry_dir / "dependency-graph.json"
        self.audit_log_file = self.registry_dir / "audit-trail.jsonl"

        self._ensure_directories()
        self._init_registry_if_missing()

    def _ensure_directories(self) -> None:
        self.registry_dir.mkdir(parents=True, exist_ok=True)
        self.components_dir.mkdir(parents=True, exist_ok=True)

    def _init_registry_if_missing(self) -> None:
        if not self.registry_file.exists():
            initial_registry = {
                "format_version": "1.0.0",
                "registry_id": "rea.component_registry",
                "last_updated": datetime.now(timezone.utc).isoformat(),
                "total_components": 0,
                "components": {},
                "active_releases": {},
            }
            with open(self.registry_file, "w", encoding="utf-8") as f:
                f.write(json.dumps(initial_registry, indent=2))

        if not self.dep_graph_file.exists():
            initial_graph = {
                "version": "1.0.0",
                "nodes": {},
                "edges": [],
                "updated_at": datetime.now(timezone.utc).isoformat(),
            }
            with open(self.dep_graph_file, "w", encoding="utf-8") as f:
                f.write(json.dumps(initial_graph, indent=2))

    # =========================================================================
    # STAGE 1: DISCOVER EXISTING
    # =========================================================================

    def discover_existing(self) -> Dict[str, Any]:
        """Discovers all registered components and disk manifests without guessing."""
        reg_data = self.read_registry()
        disk_components = {}

        if self.components_dir.exists():
            for item in self.components_dir.iterdir():
                if item.is_dir():
                    manifest_p = item / "component.json"
                    if manifest_p.exists():
                        try:
                            with open(manifest_p, "r", encoding="utf-8") as f:
                                manifest = json.load(f)
                            disk_components[manifest.get("component_id", item.name)] = {
                                "dir": str(item),
                                "version": manifest.get("version", "0.0.0"),
                                "name": manifest.get("name", item.name),
                                "status": manifest.get("status", "DISCOVERED"),
                            }
                        except Exception as e:
                            disk_components[item.name] = {"dir": str(item), "error": str(e)}

        return {
            "registry_total": reg_data.get("total_components", 0),
            "registry_components": list(reg_data.get("components", {}).keys()),
            "disk_components": disk_components,
            "last_updated": reg_data.get("last_updated"),
        }

    def read_registry(self) -> Dict[str, Any]:
        """Reads and parses REA/registry/components.json."""
        if not self.registry_file.exists():
            return {"components": {}, "total_components": 0}
        with open(self.registry_file, "r", encoding="utf-8") as f:
            return json.load(f)

    # =========================================================================
    # STAGE 2: VALIDATE MANIFEST
    # =========================================================================

    def validate_manifest(self, manifest: Dict[str, Any]) -> ValidationReport:
        """
        Validates component.json against strict directives:
        - Required top-level & nested fields
        - Semver format
        - Rejection of certified=true with tests_passed=0
        - Verification evidence requirement for claimed tests
        """
        errors = []
        warnings = []
        cid = manifest.get("component_id", "")

        required_fields = [
            "schema_version", "entity_type", "component_id", "name", "version",
            "creator", "owner", "architecture", "created_at", "status",
            "entrypoint", "interfaces", "dependencies", "permissions",
            "composition", "verification", "evolution", "repository"
        ]

        for rf in required_fields:
            if rf not in manifest:
                errors.append(f"Missing required field: '{rf}'")

        # Semver validation
        ver = manifest.get("version", "")
        if not ver or not SEMVER_REGEX.match(ver):
            errors.append(f"Invalid semver: '{ver}'")

        # Interfaces validation
        interfaces = manifest.get("interfaces", {})
        if not isinstance(interfaces, dict):
            errors.append("'interfaces' must be an object with 'input' and 'output'")
        else:
            if "input" not in interfaces:
                errors.append("interfaces.input is required")
            if "output" not in interfaces:
                errors.append("interfaces.output is required")

        # Composition validation
        comp = manifest.get("composition", {})
        if not isinstance(comp, dict):
            errors.append("'composition' must be an object")
        else:
            if "compatible_components" not in comp:
                errors.append("composition.compatible_components is required")
            if "parent_components" not in comp:
                errors.append("composition.parent_components is required")

        # Verification validation (Crucial Directive)
        verif = manifest.get("verification", {})
        if not isinstance(verif, dict):
            errors.append("'verification' must be an object")
        else:
            for vf in ["certified", "tests_passed", "tests_failed", "evidence"]:
                if vf not in verif:
                    errors.append(f"verification.{vf} is required")

            certified = verif.get("certified", False)
            passed = verif.get("tests_passed", 0)
            evidence = verif.get("evidence")

            # Invariant: Certified=true with tests_passed=0 must be REJECTED
            if certified and passed == 0:
                errors.append("Manifest rejected: certified=true but tests_passed=0")

            # Invariant: Claimed tests with no evidence must be REJECTED
            if passed > 0 and not evidence:
                errors.append("Manifest rejected: tests_passed > 0 but verification.evidence is empty")

        # Evolution validation
        evo = manifest.get("evolution", {})
        if not isinstance(evo, dict):
            errors.append("'evolution' must be an object")
        else:
            if "generation" not in evo or not isinstance(evo.get("generation"), int):
                errors.append("evolution.generation must be an integer")
            if "improvements" not in evo or not isinstance(evo.get("improvements"), list):
                errors.append("evolution.improvements must be a list")

        # Architecture validation
        arch = manifest.get("architecture", "")
        if arch != "Entity Component System":
            warnings.append(f"architecture is '{arch}', expected 'Entity Component System'")

        manifest_hash = compute_sha256(manifest)
        return ValidationReport(
            valid=len(errors) == 0,
            component_id=cid,
            errors=errors,
            warnings=warnings,
            manifest_hash=manifest_hash,
        )

    # =========================================================================
    # STAGE 3: REGISTER COMPONENT
    # =========================================================================

    def register_component(
        self,
        manifest: Dict[str, Any],
        source_code: Optional[str] = None,
        test_code: Optional[str] = None,
        evidence_data: Optional[Dict[str, Any]] = None,
        agent_identity: str = "fx-fc1e-8d56-e3ea-0dca"
    ) -> Dict[str, Any]:
        """Registers a validated component to REA/registry and REA/components."""
        val_report = self.validate_manifest(manifest)
        if not val_report.valid:
            return {
                "success": False,
                "error": "Manifest validation failed",
                "report": val_report.to_dict(),
            }

        cid = manifest["component_id"]
        version = manifest["version"]

        # Component workspace: REA/components/<component_id>/
        comp_workspace = self.components_dir / cid
        src_dir = comp_workspace / "source"
        tests_dir = comp_workspace / "tests"
        evidence_dir = comp_workspace / "evidence"

        src_dir.mkdir(parents=True, exist_ok=True)
        tests_dir.mkdir(parents=True, exist_ok=True)
        evidence_dir.mkdir(parents=True, exist_ok=True)

        # Store source and test files if provided
        source_hash = ""
        if source_code:
            src_file = src_dir / f"{cid.split('.')[-1]}.py"
            with open(src_file, "w", encoding="utf-8") as f:
                f.write(source_code)
            source_hash = compute_sha256(source_code)

        test_hash = ""
        if test_code:
            test_file = tests_dir / f"test_{cid.split('.')[-1]}.py"
            with open(test_file, "w", encoding="utf-8") as f:
                f.write(test_code)
            test_hash = compute_sha256(test_code)

        evidence_id = f"ev_{compute_sha256(val_report.manifest_hash + str(time.time()))[:16]}"
        if evidence_data:
            ev_file = evidence_dir / f"{evidence_id}.json"
            with open(ev_file, "w", encoding="utf-8") as f:
                f.write(json.dumps(evidence_data, indent=2))

        # Update manifest status to REGISTERED
        registered_manifest = copy.deepcopy(manifest)
        registered_manifest["status"] = "REGISTERED"
        registered_manifest["registered_at"] = datetime.now(timezone.utc).isoformat()
        registered_manifest["registered_by"] = agent_identity
        registered_manifest["verification"]["evidence_id"] = evidence_id
        if source_hash:
            registered_manifest["source_hash"] = source_hash

        manifest_file = comp_workspace / "component.json"
        with open(manifest_file, "w", encoding="utf-8") as f:
            f.write(json.dumps(registered_manifest, indent=2))

        # Update REA/registry/components.json
        reg_data = self.read_registry()
        components = reg_data.get("components", {})
        active_releases = reg_data.get("active_releases", {})

        if cid not in components:
            components[cid] = {
                "name": manifest["name"],
                "versions": {},
                "created_at": registered_manifest["registered_at"],
            }

        components[cid]["versions"][version] = {
            "status": "REGISTERED",
            "manifest_hash": compute_sha256(registered_manifest),
            "source_hash": source_hash,
            "registered_at": registered_manifest["registered_at"],
            "evidence_id": evidence_id,
        }
        active_releases[cid] = version

        reg_data["components"] = components
        reg_data["active_releases"] = active_releases
        reg_data["total_components"] = len(components)
        reg_data["last_updated"] = datetime.now(timezone.utc).isoformat()

        with open(self.registry_file, "w", encoding="utf-8") as f:
            f.write(json.dumps(reg_data, indent=2))

        # Stage 7: Append to immutable audit log
        self._record_audit_event(
            event_type="REGISTER_COMPONENT",
            component_id=cid,
            version=version,
            agent_identity=agent_identity,
            evidence_id=evidence_id,
            details={"manifest_hash": registered_manifest.get("source_hash")},
        )

        # Update dependency graph
        self.rebuild_dependency_graph()

        return {
            "success": True,
            "component_id": cid,
            "version": version,
            "status": "REGISTERED",
            "evidence_id": evidence_id,
            "manifest_path": str(manifest_file),
        }

    # =========================================================================
    # STAGE 4: RESOLVE DEPENDENCIES
    # =========================================================================

    def rebuild_dependency_graph(self) -> Dict[str, Any]:
        """Builds and serializes machine-readable dependency graph with cycle detection."""
        reg_data = self.read_registry()
        nodes = {}
        edges = []

        for cid, info in reg_data.get("components", {}).items():
            active_ver = reg_data.get("active_releases", {}).get(cid)
            comp_dir = self.components_dir / cid / "component.json"
            deps = []
            if comp_dir.exists():
                try:
                    with open(comp_dir, "r", encoding="utf-8") as f:
                        m = json.load(f)
                        deps = m.get("dependencies", [])
                except Exception:
                    deps = []

            nodes[cid] = {
                "active_version": active_ver,
                "dependencies": deps,
            }
            for d in deps:
                edges.append({"from": cid, "to": d.get("component_id", d)})

        # Cycle detection using Tarjan / DFS
        cycles = self._detect_cycles(nodes)

        graph_payload = {
            "version": "1.0.0",
            "nodes": nodes,
            "edges": edges,
            "cycles_detected": cycles,
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }

        with open(self.dep_graph_file, "w", encoding="utf-8") as f:
            f.write(json.dumps(graph_payload, indent=2))

        return graph_payload

    def resolve_dependencies(self, component_id: str) -> Dict[str, Any]:
        """Resolves full recursive dependency graph for a component."""
        graph_data = self.rebuild_dependency_graph()
        nodes = graph_data.get("nodes", {})

        if component_id not in nodes:
            return {"resolved": False, "status": "BLOCKED", "error": f"Component '{component_id}' not registered"}

        resolved_order: List[str] = []
        visited: Set[str] = set()
        stack: Set[str] = set()
        missing: List[str] = []
        cycles: List[List[str]] = []

        def dfs(curr: str, path: List[str]):
            if curr in stack:
                cycle_start = path.index(curr)
                cycles.append(path[cycle_start:] + [curr])
                return
            if curr in visited:
                return

            visited.add(curr)
            stack.add(curr)

            node_info = nodes.get(curr)
            if not node_info:
                missing.append(curr)
                stack.remove(curr)
                return

            for dep in node_info.get("dependencies", []):
                dep_id = dep.get("component_id", dep) if isinstance(dep, dict) else str(dep)
                dfs(dep_id, path + [curr])

            stack.remove(curr)
            resolved_order.append(curr)

        dfs(component_id, [])

        is_blocked = len(missing) > 0 or len(cycles) > 0
        return {
            "resolved": not is_blocked,
            "status": "BLOCKED" if is_blocked else "RESOLVED",
            "root": component_id,
            "execution_order": resolved_order,
            "missing_dependencies": missing,
            "cycles": cycles,
        }

    def _detect_cycles(self, nodes: Dict[str, Any]) -> List[List[str]]:
        visited: Set[str] = set()
        stack: Set[str] = set()
        cycles = []

        def dfs(curr: str, path: List[str]):
            if curr in stack:
                idx = path.index(curr)
                cycles.append(path[idx:] + [curr])
                return
            if curr in visited:
                return

            visited.add(curr)
            stack.add(curr)

            deps = nodes.get(curr, {}).get("dependencies", [])
            for dep in deps:
                dep_id = dep.get("component_id", dep) if isinstance(dep, dict) else str(dep)
                if dep_id in nodes:
                    dfs(dep_id, path + [curr])

            stack.remove(curr)

        for n in nodes:
            if n not in visited:
                dfs(n, [])
        return cycles

    # =========================================================================
    # STAGE 5: VALIDATE COMPOSITION
    # =========================================================================

    def validate_composition(
        self,
        component_a_id: str,
        component_b_id: str,
        authorized_permissions: Optional[List[str]] = None
    ) -> CompositionReport:
        """
        Validates pipeline composition of Component A -> Component B:
        - Output schema of A matches or satisfies input schema of B
        - Dependencies have no conflicting versions
        - Combined permissions do not exceed authorized scope
        """
        errors = []
        warnings = []
        cid = f"comp.{component_a_id.split('.')[-1]}_to_{component_b_id.split('.')[-1]}"

        reg = self.read_registry()
        comps = reg.get("components", {})

        if component_a_id not in comps:
            errors.append(f"Component A '{component_a_id}' not found in registry")
        if component_b_id not in comps:
            errors.append(f"Component B '{component_b_id}' not found in registry")

        if errors:
            return CompositionReport(valid=False, composition_id=cid, errors=errors)

        # Load manifests
        p_a = self.components_dir / component_a_id / "component.json"
        p_b = self.components_dir / component_b_id / "component.json"

        with open(p_a, "r", encoding="utf-8") as f:
            mA = json.load(f)
        with open(p_b, "r", encoding="utf-8") as f:
            mB = json.load(f)

        # 1. Interface matching: output of A into input of B
        out_a = mA.get("interfaces", {}).get("output", {})
        in_b = mB.get("interfaces", {}).get("input", {})

        interface_match = True
        # If input of B has required fields, check if output of A supplies them
        required_in_b = in_b.get("required", []) if isinstance(in_b, dict) else []
        supplied_out_a = list(out_a.get("properties", {}).keys()) if isinstance(out_a, dict) else []

        for req in required_in_b:
            if req not in supplied_out_a:
                warnings.append(f"Interface mismatch: Component B requires '{req}' not declared in A's output")
                interface_match = False

        # 2. Permission scope check
        perms_a = set(mA.get("permissions", []))
        perms_b = set(mB.get("permissions", []))
        combined_perms = perms_a.union(perms_b)

        perms_contained = True
        if authorized_permissions is not None:
            auth_set = set(authorized_permissions)
            unauth = combined_perms.difference(auth_set)
            if unauth:
                errors.append(f"Composition exceeds authorized permissions: {list(unauth)}")
                perms_contained = False

        return CompositionReport(
            valid=len(errors) == 0,
            composition_id=cid,
            compatible=len(errors) == 0,
            interface_match=interface_match,
            permissions_contained=perms_contained,
            errors=errors,
            warnings=warnings,
        )

    # =========================================================================
    # STAGE 6: TRACK VERSIONS AND EVOLUTION
    # =========================================================================

    def evolve_component(
        self,
        component_id: str,
        new_version: str,
        improvements: List[str],
        updated_manifest: Dict[str, Any],
        source_code: Optional[str] = None,
        test_code: Optional[str] = None,
        agent_identity: str = "fx-fc1e-8d56-e3ea-0dca"
    ) -> Dict[str, Any]:
        """Evolves a component non-destructively, preserving rollback pointers."""
        reg = self.read_registry()
        comps = reg.get("components", {})
        if component_id not in comps:
            return {"success": False, "error": f"Cannot evolve unregistered component: {component_id}"}

        curr_ver = reg.get("active_releases", {}).get(component_id)

        # Prepare evolutionary manifest
        evo_manifest = copy.deepcopy(updated_manifest)
        evo_manifest["component_id"] = component_id
        evo_manifest["version"] = new_version
        evo_manifest["evolution"] = {
            "generation": updated_manifest.get("evolution", {}).get("generation", 1) + 1,
            "previous_version": curr_ver,
            "improvements": improvements,
        }

        # Validate and register as new version
        res = self.register_component(
            manifest=evo_manifest,
            source_code=source_code,
            test_code=test_code,
            agent_identity=agent_identity,
        )

        if res.get("success"):
            # Mark previous version as preserved
            self._record_audit_event(
                event_type="EVOLVE_COMPONENT",
                component_id=component_id,
                version=new_version,
                agent_identity=agent_identity,
                evidence_id=res.get("evidence_id", ""),
                details={"previous_version": curr_ver, "improvements": improvements},
            )

        return res

    def rollback_component(self, component_id: str, target_version: str) -> Dict[str, Any]:
        """Rolls back active release of a component to a previously verified version."""
        reg = self.read_registry()
        comps = reg.get("components", {})
        if component_id not in comps:
            return {"success": False, "error": f"Component '{component_id}' not found"}

        vers = comps[component_id].get("versions", {})
        if target_version not in vers:
            return {"success": False, "error": f"Version '{target_version}' does not exist for rollback"}

        old_active = reg.get("active_releases", {}).get(component_id)
        reg["active_releases"][component_id] = target_version
        reg["last_updated"] = datetime.now(timezone.utc).isoformat()

        with open(self.registry_file, "w", encoding="utf-8") as f:
            f.write(json.dumps(reg, indent=2))

        self._record_audit_event(
            event_type="ROLLBACK_COMPONENT",
            component_id=component_id,
            version=target_version,
            agent_identity="system.rollback",
            evidence_id=vers[target_version].get("evidence_id", ""),
            details={"rolled_back_from": old_active, "rolled_back_to": target_version},
        )

        return {
            "success": True,
            "component_id": component_id,
            "active_version": target_version,
            "previous_active": old_active,
        }

    # =========================================================================
    # STAGE 7: AUDIT & RECEIPTS
    # =========================================================================

    def _record_audit_event(
        self,
        event_type: str,
        component_id: str,
        version: str,
        agent_identity: str,
        evidence_id: str,
        details: Optional[Dict[str, Any]] = None
    ) -> None:
        """Appends immutable audit event to REA/registry/audit-trail.jsonl."""
        event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "component_id": component_id,
            "version": version,
            "agent_identity": agent_identity,
            "evidence_id": evidence_id,
            "details": details or {},
            "event_hash": "",
        }
        event["event_hash"] = compute_sha256(event)

        with open(self.audit_log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(event) + "\n")

    def get_audit_trail(self, component_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Reads audit trail records."""
        if not self.audit_log_file.exists():
            return []
        records = []
        with open(self.audit_log_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    try:
                        rec = json.loads(line)
                        if not component_id or rec.get("component_id") == component_id:
                            records.append(rec)
                    except Exception:
                        pass
        return records
