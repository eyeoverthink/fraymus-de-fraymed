"""
Unit Tests for DE-FRAYMED Discovery Copilot and B2B Agency Foundry Engine
Validates:
1. Client Intent Classification (A: App ideas, B: Learning services, C: Agentic build, with C fallback)
2. Pain Grounding (Token recall thresholding, verbatim snapping, ungrounded drops)
3. Discovery Brief Synthesis (budget, timeline, tools, summary)
4. Vertical Playbook Engine (Deterministic leak scoring, tier mapping, teardown placeholder rendering)
5. Agent Blueprint Generation (triggers, tools, EyeOverThink human-approval checkpoint, risk)
6. Proposal Draft SOW Generation (milestones, phases, $[set price] placeholders)
7. Turnkey Business Recipes (agentic_discovery_brief, vertical_playbook_teardown, agent_blueprint_forge)
8. MCP Server Integration (tool registration and execution receipts)
9. Sovereign API Gateway Integration (REST endpoint routing)
"""

import unittest
from ecs.discovery_copilot import (
    ClientIntentClassifier,
    PainGrounder,
    DiscoveryBriefSynthesizer,
    VerticalPlaybookEngine,
    AgentBlueprintGenerator,
    ProposalGenerator,
    ResearchCrawler,
    DiscoveryCopilotSystem,
)
from ecs.core import EntityManager
from ecs.components import (
    MASK_DISCOVERY_INTENT,
    MASK_PAIN_GROUNDING,
    MASK_DISCOVERY_BRIEF,
    MASK_VERTICAL_PLAYBOOK,
    MASK_AGENT_BLUEPRINT,
    MASK_PROPOSAL_SOW,
    ClientIntentComponent,
    PainGroundingComponent,
    DiscoveryBriefComponent,
    VerticalPlaybookComponent,
    AgentBlueprintComponent,
    ProposalDraftComponent,
)
from ecs.component_catalog import ComponentCatalog
from ecs.solution_recipes import SolutionDeployer, RecipeRegistry
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestClientIntentClassifier(unittest.TestCase):
    def setUp(self):
        self.classifier = ClientIntentClassifier()

    def test_classify_intent_a_app_ideas(self):
        text = "I have a concept for a new mobile application that connects artists with collectors."
        res = self.classifier.classify(text)
        self.assertEqual(res["intent"], "A")
        self.assertIn("App Ideas", res["label"])
        self.assertGreaterEqual(res["confidence"], 0.70)

    def test_classify_intent_b_learning(self):
        text = "We want our engineering team to learn how to build agentic workflows with a hands-on workshop."
        res = self.classifier.classify(text)
        self.assertEqual(res["intent"], "B")
        self.assertIn("Learning", res["label"])
        self.assertGreaterEqual(res["confidence"], 0.70)

    def test_classify_intent_c_agentic_build(self):
        text = "Our front desk is overwhelmed by repetitive phone calls. We need an autonomous workflow to handle dispatch and intake."
        res = self.classifier.classify(text)
        self.assertEqual(res["intent"], "C")
        self.assertIn("Agentic Build", res["label"])

    def test_fallback_to_intent_c(self):
        text = "Hello there. Let's talk about our operations."
        res = self.classifier.classify(text)
        self.assertEqual(res["intent"], "C")
        self.assertTrue(res["is_fallback"])
        self.assertIn("Operator notice", res)


class TestPainGrounder(unittest.TestCase):
    def setUp(self):
        self.grounder = PainGrounder(threshold=0.65)
        self.transcript = (
            "We miss 35-40 calls every week during lunch hours. "
            "Front desk is overwhelmed by repetitive insurance checks. "
            "We lose around $8,500 monthly because patients call another clinic. "
            "Staff cannot keep up with manual data entry into Dentrix."
        )

    def test_verbatim_grounding_positive(self):
        claimed = [
            "We miss 35-40 calls every week during lunch hours",
            "We lose around $8,500 monthly because patients call another clinic",
        ]
        grounded, missed = self.grounder.ground_candidates(self.transcript, claimed)
        self.assertEqual(len(grounded), 2)
        self.assertEqual(len(missed), 0)
        self.assertGreaterEqual(grounded[0]["recall"], 0.65)
        self.assertIn("35-40 calls", grounded[0]["source_sentence"])

    def test_ungrounded_quote_rejected(self):
        claimed = [
            "Our servers crash every single Tuesday morning due to cloud overload",
        ]
        grounded, missed = self.grounder.ground_candidates(self.transcript, claimed)
        self.assertEqual(len(grounded), 0)
        self.assertEqual(len(missed), 1)

    def test_auto_ground_pain_points(self):
        res = self.grounder.ground_pain_points(self.transcript)
        self.assertIn("grounded_quotes", res)
        self.assertGreater(len(res["grounded_quotes"]), 0)


class TestDiscoveryBriefSynthesizer(unittest.TestCase):
    def setUp(self):
        self.synthesizer = DiscoveryBriefSynthesizer()
        self.transcript = (
            "We miss 35 calls a week. Front desk is completely overwhelmed. "
            "We lose $8,500 monthly. Dentrix is our current tool. "
            "Budget is around $20,000 and we need this live in 3 weeks."
        )

    def test_synthesize_brief(self):
        brief = self.synthesizer.synthesize("Oakland Dental", "Dr. Vance", self.transcript)
        self.assertEqual(brief["company_name"], "Oakland Dental")
        self.assertEqual(brief["contact_name"], "Dr. Vance")
        self.assertEqual(brief["intent"]["intent"], "C")
        self.assertGreater(len(brief["grounded_pain_points"]), 0)
        self.assertEqual(brief["constraints"]["timeline"], "3 weeks")
        self.assertIn("Dentrix", brief["constraints"]["current_tools"])
        self.assertIn("$20,000", brief["constraints"]["stated_budget"])


class TestVerticalPlaybookEngine(unittest.TestCase):
    def setUp(self):
        self.engine = VerticalPlaybookEngine()

    def test_playbook_listing(self):
        playbooks = self.engine.list_playbooks()
        self.assertIn("oakland_front_desk", playbooks)
        pb = self.engine.get_playbook("oakland_front_desk")
        self.assertEqual(pb["name"], "Oakland Front Desk Sprint")

    def test_scoring_rubric_deterministic(self):
        findings = {
            "unanswered_lunch_calls": "Misses 35 calls per week during peak lunch",
            "manual_insurance_verification": "Takes 20 minutes per patient",
            "patient_competitor_churn": "Patients leave for other clinic",
        }
        score_res = self.engine.score_playbook("oakland_front_desk", findings)
        self.assertEqual(score_res["playbook_id"], "oakland_front_desk")
        self.assertGreaterEqual(score_res["total_score"], 60)
        self.assertIn(score_res["tier"], ["Teardown now", "Worth a teardown"])

    def test_teardown_script_rendering(self):
        findings = {
            "unanswered_lunch_calls": "35 dropped calls weekly",
        }
        placeholders = {
            "company_name": "Oakland Smiles",
            "contact_name": "Dr. Vance",
            "missed_calls_per_week": "35",
            "monthly_leak": "$8,500",
        }
        teardown = self.engine.render_teardown_script("oakland_front_desk", findings, placeholders)
        self.assertIn("Oakland Smiles", teardown["rendered_script"])
        self.assertIn("$8,500", teardown["rendered_script"])
        self.assertIn("35", teardown["rendered_script"])


class TestAgentBlueprintAndProposal(unittest.TestCase):
    def setUp(self):
        self.bp_gen = AgentBlueprintGenerator()
        self.prop_gen = ProposalGenerator()
        self.brief = {
            "company_name": "Oakland Dental",
            "contact_name": "Dr. Vance",
            "summary": "Front desk autonomous receptionist",
            "constraints": {"current_tools": ["Dentrix"], "timeline": "3 weeks"},
            "grounded_pain_points": [
                {"quote": "We miss 35 calls a week"},
                {"quote": "We lose $8,500 monthly"},
            ]
        }

    def test_blueprint_generation(self):
        bp = self.bp_gen.generate(self.brief)
        self.assertIn("Oakland Dental", bp["agent_name"])
        self.assertIn("EyeOverThink", bp["human_approval_checkpoint"]["governance_rule"])
        self.assertTrue(bp["human_approval_checkpoint"]["required"])
        self.assertIn("Dentrix", bp["tools_required"])

        md = self.bp_gen.to_markdown(bp)
        self.assertIn("# Autonomous Agent Blueprint", md)
        self.assertIn("Human Approval Checkpoint", md)

    def test_proposal_generation(self):
        prop = self.prop_gen.generate(self.brief, tier="standard_deployment")
        self.assertEqual(prop["client_name"], "Oakland Dental")
        self.assertEqual(len(prop["phases"]), 3)
        self.assertIn("$[set price", prop["pricing"]["total_investment"])
        self.assertIn("# Statement of Work", prop["sow_document"])


class TestTurnkeyRecipesAndCatalog(unittest.TestCase):
    def setUp(self):
        self.em = EntityManager()
        self.deployer = SolutionDeployer(self.em)

    def test_component_catalog_tier_11(self):
        catalog = ComponentCatalog()
        self.assertIn("11_DISCOVERY_AND_PLAYBOOK", catalog.TIERS)
        all_comps = catalog.get_all_components()
        self.assertIn("ClientIntentComponent", all_comps)
        self.assertIn("PainGroundingComponent", all_comps)
        self.assertIn("DiscoveryBriefComponent", all_comps)
        self.assertIn("VerticalPlaybookComponent", all_comps)
        self.assertIn("AgentBlueprintComponent", all_comps)
        self.assertIn("ProposalDraftComponent", all_comps)

    def test_deploy_discovery_brief_recipe(self):
        res = self.deployer.deploy_recipe("agentic_discovery_brief", {
            "company_name": "Acme Health",
            "contact_name": "Alice",
            "transcript": "We miss 40 calls a week and lose $10,000 monthly."
        })
        self.assertTrue(res["success"])
        self.assertEqual(res["recipe_id"], "agentic_discovery_brief")
        self.assertIn("brief", res)
        self.assertIn("sha256", res)

    def test_deploy_playbook_teardown_recipe(self):
        res = self.deployer.deploy_recipe("vertical_playbook_teardown", {
            "company_name": "Bay Dental",
            "playbook_id": "oakland_front_desk",
            "findings": {"unanswered_lunch_calls": "40 calls dropped"},
            "placeholders": {"company_name": "Bay Dental", "monthly_leak": "$10,000"}
        })
        self.assertTrue(res["success"])
        self.assertIn("score", res)
        self.assertIn("teardown", res)

    def test_deploy_blueprint_forge_recipe(self):
        res = self.deployer.deploy_recipe("agent_blueprint_forge", {
            "company_name": "Bay Dental",
            "tools": ["Dentrix", "Twilio"]
        })
        self.assertTrue(res["success"])
        self.assertIn("blueprint", res)
        self.assertIn("proposal", res)


class TestMcpAndApiGateway(unittest.TestCase):
    def setUp(self):
        self.mcp = LocalMcpServer()
        self.api = SovereignApiGateway()

    def test_mcp_discovery_brief_tool(self):
        tools = [t["name"] for t in self.mcp.list_tools()]
        self.assertIn("defraymed_discovery_brief", tools)
        self.assertIn("defraymed_playbook_teardown", tools)
        self.assertIn("defraymed_agent_blueprint", tools)
        self.assertIn("defraymed_proposal_draft", tools)

        res = self.mcp.call_tool("defraymed_discovery_brief", {
            "company_name": "Pilot Clinic",
            "contact_name": "Bob",
            "raw_transcript": "We miss 25 calls every week and lose $5,000."
        })
        self.assertTrue(res.get("success"))
        self.assertIn("brief", res["result"])

    def test_api_gateway_discovery_endpoints(self):
        res_brief = self.api.handle_request("discovery/brief", {
            "company_name": "Oakland Wellness",
            "contact_name": "Carol",
            "raw_transcript": "Our front desk is overwhelmed by call volume."
        })
        self.assertTrue(res_brief.get("success"))
        self.assertIn("discovery_brief", res_brief)

        res_pb = self.api.handle_request("playbook/teardown", {
            "action": "list_playbooks"
        })
        self.assertTrue(res_pb.get("success"))
        self.assertIn("oakland_front_desk", res_pb["playbook_teardown"])


if __name__ == "__main__":
    unittest.main()
