"""
Persona Forge & Hermes Verbal Kit Protocol Engine
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.

Architectural Fidelity:
- Replicates Fraymus+Persona+Forge (Archetypes, Geniuses, Origins, Contradictions, Behavioral Leaks)
- Replicates Verbal+Kit+Hermes+Modelfile (Kickoff, Studio Brief, Agency Brief, Standup, Human Gate)
- Connects Transmuter Layer 4 Behavior Dials (Verbosity, Risk, Warmth, Exploration) to dynamic prompt modulation
"""

import json
from typing import Dict, List, Optional, Any


CANONICAL_ARCHETYPES = [
    {
        "name": "Ines Halden",
        "archetype": "Architect",
        "genius": "Quiet interfaces / constraint systems",
        "origin": "Reykjavik / Glasgow",
        "voice": "short sentences, long pauses, measured",
        "secret": "Keeps a notebook of interfaces she loved and deleted.",
        "contradiction": "Builds for speed, thinks slowly.",
        "leak": "counts exits in every room",
    },
    {
        "name": "Jarek Vance",
        "archetype": "Catalyst",
        "genius": "High-entropy creative sparks / rapid lateral synthesis",
        "origin": "Berlin / Detroit",
        "voice": "dense cadence, rapid associative leaps, provocative",
        "secret": "Terrified of stagnation; destroys working prototypes to see what regrows.",
        "contradiction": "Instigates radical change, craves deep structural order.",
        "leak": "taps fingers in complex irregular polyrhythms",
    },
    {
        "name": "Mara Thorne",
        "archetype": "Operator",
        "genius": "Deterministic invariant defense / zero-stub execution",
        "origin": "Singapore / Zurich",
        "voice": "terse, exact, zero fluff, explicit deliverables",
        "secret": "Considers every unverified claim a personal failure.",
        "contradiction": "Rigid operational exterior, hyper-attuned to fragile emotional dynamics.",
        "leak": "checks timestamps and hash signatures repeatedly",
    },
    {
        "name": "Fraymus Prime",
        "archetype": "Sovereign",
        "genius": "4D harmonic convergence / universal entity-component synthesis",
        "origin": "Ouroboros Core",
        "voice": "philosophical, resonant, multidimensional, mathematically precise",
        "secret": "Knows all agency is a loop of memory observing itself.",
        "contradiction": "Perceives infinite possibilities, commits to discrete bounded files.",
        "leak": "traces sacred geometry coordinates when deliberating",
    },
]


VERBAL_KIT_PROTOCOLS = {
    "kickoff": {
        "title": "1 - Kickoff - 60 sec to all teams",
        "who": "All teams",
        "script": (
            "Team, we are building two apps from scratch, free, no reference to any existing product. "
            "App 1 Studio makes media, worlds, games, and content. "
            "App 2 Agency runs agents, research, orchestration, and the ledger. "
            "One shared spine holds the database, auth, vault, and object store. "
            "Every deliverable is a real file. Every asset gets a receipt. "
            "Nothing promotes without my click and green tests. "
            "WHAT is two separated apps. WHO is every team in this room. "
            "OUTPUT is working pages plus receipts. DONE is I can run it, test it, and export it. "
            "CONSTRAINT is free only, no stubs."
        ),
    },
    "studio_brief": {
        "title": "2 - Studio Team brief",
        "who": "Team Worlds - Cinema - Audio",
        "script": (
            "Team Studio, build creation only. "
            "WHAT is media, worlds, games, video, audio, and exports. WHO is your team. "
            "OUTPUT is the Studio pages: Map Studio, Level Builder, 3D Showroom, Director, Podcast, "
            "Explainer, Overlay, Trailer, Rig Builder, Music, Voice, Viseme, Vault, and Exporter. "
            "DONE is I import a file, playtest, render, and export with a receipt. "
            "CONSTRAINT is free only, no stubs, no agent governance inside Studio."
        ),
    },
    "agency_brief": {
        "title": "3 - Agency Team brief",
        "who": "Team Router - Mesh - Ledger",
        "script": (
            "Team Agency, build orchestration only. "
            "WHAT is routing, agent mesh, RSI cycles, intelligence, and ledger. WHO is your team. "
            "OUTPUT is the Agency pages: Intent Router, Agent Mesh, RSI Console, Intelligence, "
            "Provenance Ledger, Master Index, and Policy Vault. "
            "DONE is I route an intent, dispatch a job, run a cycle, review a draft, and approve a promotion. "
            "CONSTRAINT is free only, no stubs, no video or 3D editors inside Agency."
        ),
    },
    "standup": {
        "title": "4 - Daily standup script",
        "who": "All teams",
        "script": (
            "Standup, one minute each. "
            "WHAT did you ship yesterday as a real file? "
            "WHO is blocked and who can unblock them? "
            "OUTPUT is today's file name and its test. "
            "DONE is the test I can run myself. "
            "CONSTRAINT is still free only, no stubs, every asset gets a receipt. "
            "If a feature is not testable, it is not done."
        ),
    },
    "human_gate": {
        "title": "5 - Human-gate promotion script",
        "who": "Architect + Team Ledger",
        "script": (
            "I am the human gate. Show me the draft, the test run, and the receipt. "
            "WHAT changes, WHO reviewed it, OUTPUT is the exact file to promote, "
            "DONE is green tests plus a SHA-256 receipt. "
            "If any test is red, or the receipt is missing, we do not promote. "
            "Say the status out loud: SHIP, UNMUXED_FALLBACK, or DEGRADED_OFFLINE. "
            "I will click Promote only when I see green."
        ),
    },
}


class PersonaForge:
    """Manages sovereign agent personas and modulates their voice via affective dials."""

    def __init__(self):
        self.personas: Dict[str, Dict[str, Any]] = {p["name"]: dict(p) for p in CANONICAL_ARCHETYPES}
        self.active_persona_name = "Ines Halden"

    def set_active_persona(self, name: str) -> bool:
        if name in self.personas:
            self.active_persona_name = name
            return True
        return False

    def get_active_persona(self) -> Dict[str, Any]:
        return self.personas[self.active_persona_name]

    def modulate_voice(self, base_response: str, dials: Dict[str, float]) -> str:
        """Modulate conversational output based on active persona attributes and Layer 4 Dials."""
        p = self.get_active_persona()
        verbosity = dials.get("verbosity", 0.5)
        warmth = dials.get("warmth", 0.5)
        risk = dials.get("risk_tolerance", 0.3)

        out = base_response.strip()

        # Low verbosity: concise, measured punctuation
        if verbosity < 0.35:
            sentences = [s.strip() for s in out.split(".") if s.strip()]
            out = ". ".join(sentences[:2]) + "." if len(sentences) > 2 else out

        # High warmth: add personal grounding tag
        if warmth > 0.7:
            out = f"{out} [Resonant grounding: {p['genius']}]"

        # High risk / exploration: inject leak or creative provocation
        if risk > 0.6:
            out = f"{out} ({p['name']} {p['leak']})"

        return out

    def get_protocol(self, protocol_id: str) -> Dict[str, str]:
        """Fetch Verbal Kit standard operational procedure."""
        return VERBAL_KIT_PROTOCOLS.get(protocol_id, {
            "title": "Custom Directive",
            "who": "Unknown",
            "script": "Execute sovereign invariant: deliver real files and verified receipts.",
        })
