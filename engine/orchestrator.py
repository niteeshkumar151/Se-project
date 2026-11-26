"""
Pipeline Orchestrator & State Execution Engine.
Bridges UI / API layers with the multi-agent fleet and SQLite database persistence.
"""

from typing import Dict, Any, List, Optional
import time
import uuid
from core.database import Database
from core.models import Requirement, Stakeholder, ApprovalStatus
from agents.coordinator_agent import CoordinatorAgent
from data.case_studies import CASE_STUDIES


class PipelineOrchestrator:
    def __init__(self, db: Optional[Database] = None):
        self.db = db or Database()
        self.coordinator = CoordinatorAgent()

    def run_case_study(self, case_study_key: str) -> Dict[str, Any]:
        """Loads and executes one of the authoritative financial case studies."""
        if case_study_key not in CASE_STUDIES:
            raise ValueError(f"Unknown case study key: {case_study_key}. Available: {list(CASE_STUDIES.keys())}")

        cs = CASE_STUDIES[case_study_key]
        return self.run_custom_project(
            project_id=cs["id"],
            project_name=cs["name"],
            domain=cs["domain"],
            domain_code=cs["domain_code"],
            description=cs["description"],
            stakeholders=cs["stakeholders"],
            raw_documents=cs["raw_documents"]
        )

    def run_custom_project(
        self,
        project_name: str,
        domain: str,
        domain_code: str,
        description: str,
        stakeholders: List[Stakeholder],
        raw_documents: List[str],
        project_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Executes the complete multi-agent requirement pipeline and persists artifacts."""
        p_id = project_id or f"PRJ-{uuid.uuid4().hex[:6].upper()}"

        # Initialize Blackboard State
        state: Dict[str, Any] = {
            "project_id": p_id,
            "project_name": project_name,
            "project_domain": domain,
            "project_domain_code": domain_code,
            "project_description": description,
            "stakeholders": stakeholders,
            "raw_documents": raw_documents
        }

        # Save project entry in DB
        self.db.save_project(p_id, project_name, domain, description, status="RUNNING")
        self.db.log_audit(p_id, "System", "PROJECT_INITIALIZED", f"Started requirements engineering for {project_name}")

        # Execute Multi-Agent Pipeline via Coordinator
        final_state = self.coordinator.execute_pipeline(state)

        # Persist all generated artifacts to SQLite
        reqs = final_state.get("requirements", [])
        self.db.save_requirements(p_id, reqs)

        ambiguities = final_state.get("ambiguity_issues", [])
        self.db.save_ambiguities(p_id, ambiguities)

        conflicts = final_state.get("conflict_issues", [])
        self.db.save_conflicts(p_id, conflicts)

        compliance_mappings = final_state.get("compliance_mappings", [])
        self.db.save_compliance_mappings(p_id, compliance_mappings)

        risks = final_state.get("risk_items", [])
        self.db.save_risks(p_id, risks)

        workflow = final_state.get("sdlc_workflow")
        if workflow:
            self.db.save_sdlc_workflow(p_id, workflow)

        approvals = final_state.get("approval_queue", [])
        for apv in approvals:
            self.db.save_approval_request(p_id, apv)

        # Persist Agent Pipeline Events to Audit Trail
        events = final_state.get("pipeline_events", [])
        for ev in events:
            self.db.log_audit(
                project_id=p_id,
                agent_name=ev.get("agent_name", "Agent"),
                action=ev.get("action", "EVENT"),
                details=ev.get("details", ""),
                target_id=ev.get("target_id")
            )

        # Log completion
        self.db.save_project(p_id, project_name, domain, description, status="READY_FOR_REVIEW")
        self.db.log_audit(p_id, "CoordinatorAgent", "PIPELINE_FINALIZED", f"Successfully generated {len(reqs)} requirements and SDLC recommendation.")

        return final_state

    def resolve_human_approval(self, project_id: str, approval_id: str, action: str, approver_name: str, comments: str = "") -> bool:
        """Processes a human-in-the-loop review decision (APPROVE, REJECT, REVISE)."""
        status_map = {
            "APPROVE": ApprovalStatus.APPROVED.value,
            "REJECT": ApprovalStatus.REJECTED.value,
            "REVISE": ApprovalStatus.REVISION_REQUESTED.value
        }
        new_status = status_map.get(action.upper(), ApprovalStatus.APPROVED.value)
        self.db.resolve_approval(approval_id, new_status, approver_name, comments)
        self.db.log_audit(project_id, approver_name, f"APPROVAL_{action.upper()}", f"Item {approval_id} set to {new_status}. Comments: {comments}")
        return True
