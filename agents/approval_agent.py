"""
Human-Approval & Governance Agent.
Enforces Human-in-the-Loop (HITL) checkpoints for:
- Final requirement baselines
- High-risk security controls (CRITICAL risk items)
- Conflicting stakeholder decisions
- Regulatory legal interpretations
- SDLC model selection
"""

from typing import Dict, Any, List
import uuid
from agents.base_agent import BaseAgent
from core.models import ApprovalRequest, ApprovalStatus, Requirement, ConflictIssue


class HumanApprovalAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="HumanApprovalAgent",
            role="Human-in-the-Loop Governance Gatekeeper",
            description="Queues mandatory sign-off checkpoints for human compliance officers, CISOs, and architects."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        conflicts: List[ConflictIssue] = state.get("conflict_issues", [])
        sdlc_rankings = state.get("sdlc_rankings", [])
        approval_queue: List[ApprovalRequest] = []

        # 1. SDLC Selection Approval Request
        if sdlc_rankings:
            top = sdlc_rankings[0]
            req_sdlc = ApprovalRequest(
                id=f"APV-SDLC-{uuid.uuid4().hex[:6].upper()}",
                item_type="SDLC_RECOMMENDATION",
                item_id=top["model_name"],
                title=f"Authorize SDLC Selection: {top['model_name']}",
                summary=f"Algorithmic score {top['score']}%. {top['rationale']}",
                required_approver_role="Chief Software Architect & Project Manager",
                status=ApprovalStatus.PENDING_REVIEW.value
            )
            approval_queue.append(req_sdlc)

        # 2. Critical Risk Requirements Checkpoint
        for req in requirements:
            if req.risk_level == "CRITICAL":
                req_risk = ApprovalRequest(
                    id=f"APV-RSK-{uuid.uuid4().hex[:6].upper()}",
                    item_type="HIGH_RISK_REQUIREMENT",
                    item_id=req.id,
                    title=f"Critical Risk Sign-off for {req.id}",
                    summary=f"Requirement involves high-impact controls: '{req.statement[:90]}...'",
                    required_approver_role="Chief Information Security Officer (CISO)",
                    status=ApprovalStatus.PENDING_REVIEW.value
                )
                approval_queue.append(req_risk)

        # 3. Unresolved Conflicts Checkpoint
        for conflict in conflicts:
            if conflict.status == "OPEN":
                req_conf = ApprovalRequest(
                    id=f"APV-CONF-{uuid.uuid4().hex[:6].upper()}",
                    item_type="CONFLICT_DECISION",
                    item_id=conflict.id,
                    title=f"Reconcile Conflict: {conflict.conflict_type}",
                    summary=conflict.description,
                    required_approver_role="Lead Business Analyst & Compliance Officer",
                    status=ApprovalStatus.PENDING_REVIEW.value
                )
                approval_queue.append(req_conf)

        # 4. Final Baseline Sign-off
        req_baseline = ApprovalRequest(
            id=f"APV-BASE-{uuid.uuid4().hex[:6].upper()}",
            item_type="REQUIREMENT_BASELINE",
            item_id="SRS-BASELINE-v1.0",
            title="Final Requirements Baseline Sign-off",
            summary=f"Formal sign-off of all {len(requirements)} requirements for production development release.",
            required_approver_role="Steering Committee & Compliance Officer",
            status=ApprovalStatus.PENDING_REVIEW.value
        )
        approval_queue.append(req_baseline)

        state["approval_queue"] = approval_queue
        self.log_event("APPROVAL_GATES_ESTABLISHED", f"Enqueued {len(approval_queue)} mandatory human sign-off gates.")
        return state
