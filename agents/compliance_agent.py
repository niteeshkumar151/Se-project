"""
Compliance & Regulatory Grounding Agent.
Performs Retrieval-Augmented Grounding to map requirements to financial regulations:
PCI-DSS v4.0, GDPR, SOX 404, Basel III/IV, ISO 27001, and RBI Master Directions.
Generates citation links, mandatory control lists, and identifies regulatory compliance gaps.
"""

from typing import Dict, Any, List
import uuid
from agents.base_agent import BaseAgent
from core.models import Requirement, ComplianceMapping
from core.knowledge_base import FinancialKnowledgeBase


class ComplianceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ComplianceAgent",
            role="Regulatory Compliance & Governance Grounder",
            description="Maps requirements to authoritative financial regulations, extracts mandatory controls, and attaches verifiable citations."
        )
        self.kb = FinancialKnowledgeBase.get_instance()

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        compliance_mappings: List[ComplianceMapping] = []
        regulatory_coverage = set()

        for req in requirements:
            text_to_ground = f"{req.statement} {req.business_justification} {' '.join(req.categories)}"
            matches = self.kb.retrieve_grounded_regulations(text_to_ground, top_k=2)

            for match in matches:
                mapping = ComplianceMapping(
                    id=f"CMP-{uuid.uuid4().hex[:6].upper()}",
                    requirement_id=req.id,
                    regulation=match["regulation"],
                    clause=match["clause_id"],
                    control_name=match["title"],
                    description=match["summary"],
                    evidence_required=match["evidence_required"],
                    confidence_score=match["confidence_score"],
                    is_mandatory=True
                )
                compliance_mappings.append(mapping)
                regulatory_coverage.add(match["regulation"])

                # Attach citation and regulation badge to requirement
                citation_str = f"{match['regulation']} ({match['clause_id']}: {match['title']})"
                if citation_str not in req.citations:
                    req.citations.append(citation_str)
                if match["regulation"] not in req.applicable_regulations:
                    req.applicable_regulations.append(match["regulation"])

                self.log_event("REGULATORY_MAPPING", f"Mapped {req.id} to {match['regulation']} [{match['clause_id']}] (Confidence: {match['confidence_score']})", req.id)

        state["compliance_mappings"] = compliance_mappings
        state["regulatory_coverage"] = list(regulatory_coverage)
        self.log_event("COMPLIANCE_GROUNDING_DONE", f"Generated {len(compliance_mappings)} grounded regulatory control mappings across {len(regulatory_coverage)} frameworks.")
        return state
