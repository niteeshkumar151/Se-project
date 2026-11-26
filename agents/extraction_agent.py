"""
Requirement Extraction Agent.
Extracts structured functional and non-functional candidate requirements
from unstructured stakeholder conversations, transcripts, and domain policies.
"""

from typing import Dict, Any, List
import uuid
import re
from agents.base_agent import BaseAgent
from core.models import Requirement, RequirementPriority, ApprovalStatus
from core.security import SecurityManager


class RequirementExtractionAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="RequirementExtractionAgent",
            role="Requirement Extraction & Entity Parsing",
            description="Extracts structured requirement candidates from unstructured conversations and documents."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        raw_documents: List[str] = state.get("raw_documents", [])
        stakeholders = state.get("stakeholders", [])
        extracted_requirements: List[Requirement] = []

        counter = 1
        prefix = state.get("project_domain_code", "FIN")

        # 1. Process Stakeholder Raw Inputs
        for sh in stakeholders:
            combined_inputs = list(sh.raw_inputs)
            # incorporate adaptive answers from stakeholder agent
            for q, ans in sh.adaptive_answers.items():
                combined_inputs.append(f"Follow-up clarified: {ans}")

            for snippet in combined_inputs:
                masked_snippet, pii_stats = SecurityManager.mask_pii_and_financial_data(snippet)
                if pii_stats:
                    self.log_event("PII_MASKED", f"Masked sensitive data {pii_stats} in input from {sh.name}")

                # Sentence splitter for atomic statements
                sentences = [s.strip() for s in re.split(r"[.\n]+", masked_snippet) if len(s.strip()) > 15]

                for sent in sentences:
                    req_id = f"FR-{prefix}-{counter:03d}"
                    counter += 1

                    # Determine initial priority heuristic
                    priority = RequirementPriority.HIGH.value
                    if any(w in sent.lower() for w in ["must", "critical", "mandatory", "essential", "immediately", "zero-trust"]):
                        priority = RequirementPriority.CRITICAL.value
                    elif any(w in sent.lower() for w in ["should", "recommended", "preferable"]):
                        priority = RequirementPriority.MEDIUM.value
                    elif any(w in sent.lower() for w in ["could", "optional", "nice to have"]):
                        priority = RequirementPriority.LOW.value

                    req = Requirement(
                        id=req_id,
                        statement=sent if sent.endswith(".") else sent + ".",
                        categories=[],  # Populated by ClassificationAgent
                        source_stakeholder=sh.name,
                        stakeholder_role=sh.role,
                        business_justification=f"Mandated by {sh.role} to support core {state.get('project_name', 'financial')} operations.",
                        priority=priority,
                        confidence_score=0.92,
                        approval_status=ApprovalStatus.DRAFT.value,
                        raw_source_snippet=snippet[:120]
                    )
                    extracted_requirements.append(req)

        # 2. Process Raw Uploaded Documents (Policies, Legacy Specs, Incident logs)
        for doc in raw_documents:
            masked_doc, pii_stats = SecurityManager.mask_pii_and_financial_data(doc)
            paras = [p.strip() for p in masked_doc.split("\n\n") if len(p.strip()) > 25]
            for p in paras:
                if any(kw in p.lower() for kw in ["shall", "must", "require", "encrypt", "audit", "authenticate", "reconcile", "comply"]):
                    req_id = f"NFR-{prefix}-{counter:03d}"
                    counter += 1
                    req = Requirement(
                        id=req_id,
                        statement=p if p.endswith(".") else p + ".",
                        categories=[],
                        source_stakeholder="Regulatory & System Architecture Document",
                        stakeholder_role="Lead Architect & Compliance Documentation",
                        business_justification="Core institutional compliance and enterprise architectural mandate.",
                        priority=RequirementPriority.CRITICAL.value,
                        confidence_score=0.96,
                        approval_status=ApprovalStatus.DRAFT.value,
                        raw_source_snippet=p[:120]
                    )
                    extracted_requirements.append(req)

        state["requirements"] = extracted_requirements
        self.log_event("EXTRACTION_COMPLETE", f"Extracted {len(extracted_requirements)} candidate requirements.")
        return state
