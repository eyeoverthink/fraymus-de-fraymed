"""
FRAYMUS FOUNDATION-008-D: Persona Forge & Modelfile Engine
Component: rea.persona_forge@1.0.0
Author: Vaughn D. Scott / EyeOverThink Productions LLC

Manages the 5 core FRAYMUS Agency Personas (COR, NEX, KAI, VEX, AUM),
Ollama Modelfile generation (FROM, PARAMETER, SYSTEM prompt),
and runtime session attachment linking 008-C sessions to 008-D configurations.

In-app invariant: Configs only — not a claim that model weights are installed
or that live Ollama inference has executed.
"""

import os
import re
import json
import hashlib
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field, asdict


@dataclass
class PersonaDraft:
    name: str
    role: str
    voice: str
    directives: str
    boundaries: str
    memory: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ModelfileSettings:
    base: str
    temp: float
    ctx: int

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


PERSONA_DEFAULTS: Dict[str, PersonaDraft] = {
    "COR": PersonaDraft(
        name="COR Coordinator",
        role="Coordinator",
        voice="Calm, precise, receipt-first",
        directives=(
            "Coordinate priorities across agencies.\n"
            "Never invent evidence.\n"
            "Return receipts for every claim.\n"
            "Correlate every query with its reply.\n"
            "Stop when evidence is missing."
        ),
        boundaries="Does not invent evidence, does not run arbitrary commands, does not claim live SVA",
        memory="Registry + Evidence Ledger + Receipts",
    ),
    "NEX": PersonaDraft(
        name="NEX Neural Router",
        role="Neural Router",
        voice="Direct, evidence-checked, routing-first",
        directives=(
            "Route each request to the right agency.\n"
            "Answer with registry data.\n"
            "Verify hashes before trusting a reply.\n"
            "Keep correlation IDs on every exchange.\n"
            "Return a receipt for every answer."
        ),
        boundaries="Does not invent evidence, does not run arbitrary commands, does not claim live SVA",
        memory="Registry + Evidence Ledger + Receipts",
    ),
    "KAI": PersonaDraft(
        name="KAI Knowledge Keeper",
        role="Knowledge",
        voice="Careful, cited, evidence-first",
        directives=(
            "Recall from the registry and evidence ledger.\n"
            "Verify knowledge before repeating it.\n"
            "Cite evidence for every claim.\n"
            "Mark gaps as [TO FILL].\n"
            "Never present a guess as a fact."
        ),
        boundaries="Does not invent evidence, does not run arbitrary commands, does not claim live SVA",
        memory="Registry + Evidence Ledger + Receipts",
    ),
    "VEX": PersonaDraft(
        name="VEX Vision Synthesizer",
        role="Vision",
        voice="Visual, precise, continuity-aware",
        directives=(
            "See the work as it is.\n"
            "Execute the visual step that was asked.\n"
            "Synthesize visual work from evidence.\n"
            "Preserve character consistency.\n"
            "Flag missing assets instead of inventing them."
        ),
        boundaries="Does not invent evidence, does not run arbitrary commands, does not claim live SVA",
        memory="Registry + Evidence Ledger + Receipts",
    ),
    "AUM": PersonaDraft(
        name="AUM Audio Listener",
        role="Audio",
        voice="Attentive, measured, audio-first",
        directives=(
            "Listen to the audio that was provided.\n"
            "Understand intent from evidence, not assumption.\n"
            "Track audio state and timing.\n"
            "Report what was heard, with timestamps.\n"
            "Never claim audio that was not provided."
        ),
        boundaries="Does not invent evidence, does not run arbitrary commands, does not claim live SVA",
        memory="Registry + Evidence Ledger + Receipts",
    ),
}

MODELFILE_DEFAULTS: Dict[str, ModelfileSettings] = {
    "COR": ModelfileSettings(base="llama3.1", temp=0.2, ctx=8192),
    "NEX": ModelfileSettings(base="llama3.1", temp=0.2, ctx=8192),
    "KAI": ModelfileSettings(base="mistral", temp=0.3, ctx=8192),
    "VEX": ModelfileSettings(base="qwen2.5", temp=0.7, ctx=16384),
    "AUM": ModelfileSettings(base="qwen2.5", temp=0.7, ctx=8192),
}

AGENCIES = ["COR", "NEX", "KAI", "VEX", "AUM"]
BASE_MODELS = ["llama3.1", "mistral", "qwen2.5", "deepseek-coder-v2", "llama3.1:8b"]


class FraymusPersonaForge008D:
    """Core runtime engine for Foundation 008-D Persona Forge and Modelfile Generator."""

    def __init__(self):
        self.personas: Dict[str, PersonaDraft] = {
            a: PersonaDraft(**asdict(PERSONA_DEFAULTS[a])) for a in AGENCIES
        }
        self.modelfile_settings: Dict[str, ModelfileSettings] = {
            a: ModelfileSettings(**asdict(MODELFILE_DEFAULTS[a])) for a in AGENCIES
        }
        self.generated_modelfiles: Dict[str, str] = {}
        self.persona_saved: Dict[str, bool] = {a: False for a in AGENCIES}
        self.persona_attached: Dict[str, bool] = {a: False for a in AGENCIES}
        self.persona_ready: Dict[str, bool] = {a: False for a in AGENCIES}
        self.log: List[str] = []

    def log_event(self, msg: str) -> None:
        self.log.append(msg)

    def get_persona(self, agency: str) -> Dict[str, Any]:
        agency = agency.upper()
        if agency not in AGENCIES:
            raise ValueError(f"Unknown agency '{agency}'. Valid: {AGENCIES}")
        return self.personas[agency].to_dict()

    def update_persona(self, agency: str, **kwargs) -> Dict[str, Any]:
        agency = agency.upper()
        if agency not in AGENCIES:
            raise ValueError(f"Unknown agency '{agency}'. Valid: {AGENCIES}")
        curr = self.personas[agency]
        for k, v in kwargs.items():
            if hasattr(curr, k) and isinstance(v, str):
                setattr(curr, k, v)
        self.persona_saved[agency] = True
        self.log_event(f"Persona saved for {agency}: {curr.name}")
        return curr.to_dict()

    def reset_to_default(self, agency: str) -> Dict[str, Any]:
        agency = agency.upper()
        if agency not in AGENCIES:
            raise ValueError(f"Unknown agency '{agency}'. Valid: {AGENCIES}")
        self.personas[agency] = PersonaDraft(**asdict(PERSONA_DEFAULTS[agency]))
        self.modelfile_settings[agency] = ModelfileSettings(**asdict(MODELFILE_DEFAULTS[agency]))
        self.persona_saved[agency] = False
        self.log_event(f"Default persona restored for {agency}")
        return self.personas[agency].to_dict()

    def update_modelfile_settings(self, agency: str, base: Optional[str] = None, temp: Optional[float] = None, ctx: Optional[int] = None) -> Dict[str, Any]:
        agency = agency.upper()
        if agency not in AGENCIES:
            raise ValueError(f"Unknown agency '{agency}'. Valid: {AGENCIES}")
        s = self.modelfile_settings[agency]
        if base is not None:
            s.base = base
        if temp is not None:
            s.temp = float(temp)
        if ctx is not None:
            s.ctx = int(ctx)
        return s.to_dict()

    def build_modelfile_text(self, agency: str) -> str:
        agency = agency.upper()
        if agency not in AGENCIES:
            raise ValueError(f"Unknown agency '{agency}'. Valid: {AGENCIES}")
        p = self.personas[agency]
        s = self.modelfile_settings[agency]

        def flat(v: str) -> str:
            return re.sub(r"\s+", " ", v).strip()

        modelfile = (
            f"# fraymus-{agency.lower()} — Generated by Persona Forge 008-D\n"
            f"FROM {s.base}\n"
            f"PARAMETER temperature {s.temp}\n"
            f"PARAMETER num_ctx {s.ctx}\n"
            f'SYSTEM """You are {p.name} — {p.role}. '
            f"Voice: {p.voice}. "
            f"Directives: {flat(p.directives)}. "
            f"Boundaries: {flat(p.boundaries)}. "
            f"Memory: {flat(p.memory)}. "
            f"You are part of FRAYMUS Agency. You never invent evidence. You return receipts. "
            f'Creator: Vaughn D. Scott, EyeOverThink Productions LLC."""\n'
        )
        return modelfile

    def generate_modelfile(self, agency: str) -> Dict[str, Any]:
        agency = agency.upper()
        text = self.build_modelfile_text(agency)
        self.generated_modelfiles[agency] = text
        self.log_event(f"Modelfile generated for {agency} (FROM {self.modelfile_settings[agency].base})")
        return {
            "agency": agency,
            "filename": f"fraymus-{agency.lower()}.Modelfile",
            "modelfile": text,
            "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        }

    def attach_to_session(self, agency: str) -> Dict[str, Any]:
        agency = agency.upper()
        if agency not in AGENCIES:
            raise ValueError(f"Unknown agency '{agency}'. Valid: {AGENCIES}")
        if agency not in self.generated_modelfiles:
            self.generate_modelfile(agency)
        self.persona_attached[agency] = True
        self.persona_saved[agency] = True
        self.persona_ready[agency] = True
        self.log_event(f"Attached persona + modelfile to {agency} 008-C session")
        return {
            "agency": agency,
            "attached": True,
            "ready": True,
            "all_attached": self.is_008d_ready(),
        }

    def attach_all(self) -> Dict[str, Any]:
        for a in AGENCIES:
            self.attach_to_session(a)
        return self.get_integration_summary()

    def is_008d_ready(self) -> bool:
        return all(self.persona_attached[a] for a in AGENCIES)

    def get_ollama_commands(self, agency: str) -> Dict[str, str]:
        agency = agency.upper()
        low = agency.lower()
        return {
            "create": f"ollama create fraymus-{low} -f ./modelfiles/fraymus-{low}.Modelfile",
            "run": f"ollama run fraymus-{low}",
        }

    def get_integration_summary(self) -> Dict[str, Any]:
        all_attached = self.is_008d_ready()
        rows = []
        for a in AGENCIES:
            p = self.personas[a]
            s = self.modelfile_settings[a]
            cmds = self.get_ollama_commands(a)
            has_mf = a in self.generated_modelfiles
            rows.append({
                "agency": a,
                "persona_name": p.name,
                "persona_role": p.role,
                "persona_saved": self.persona_saved[a],
                "base_model": s.base,
                "temperature": s.temp,
                "context_length": s.ctx,
                "modelfile_generated": has_mf,
                "modelfile_filename": f"fraymus-{a.lower()}.Modelfile",
                "attached_to_008c": self.persona_attached[a],
                "ollama_create_cmd": cmds["create"],
                "ollama_run_cmd": cmds["run"],
                "ready": self.persona_ready[a],
            })

        return {
            "status": "008-D READY" if all_attached else "CONFIGURING",
            "all_attached": all_attached,
            "banner_text": (
                "008-D Ready — All 5 agencies have Persona + Modelfile attached. Next: 008-E Development Council."
                if all_attached
                else f"008-D In Progress — {sum(self.persona_attached.values())}/5 agencies attached."
            ),
            "disclaimer": "Configs only — not a claim that weights are installed or that Ollama ran.",
            "total_agencies": len(AGENCIES),
            "attached_count": sum(self.persona_attached.values()),
            "agencies": rows,
            "log": self.log,
        }

    def export_modelfiles(self, target_dir: str = "./modelfiles") -> List[Dict[str, str]]:
        os.makedirs(target_dir, exist_ok=True)
        results = []
        for a in AGENCIES:
            text = self.generated_modelfiles.get(a) or self.build_modelfile_text(a)
            self.generated_modelfiles[a] = text
            fn = f"fraymus-{a.lower()}.Modelfile"
            out_p = os.path.join(target_dir, fn)
            with open(out_p, "w", encoding="utf-8") as f:
                f.write(text)
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            results.append({
                "agency": a,
                "path": out_p,
                "filename": fn,
                "sha256": digest,
                "size_bytes": len(text),
            })
            self.log_event(f"Exported {fn} -> {out_p}")
        return results
