"""
Stakeholder Interaction Agent.
Conducts role-specific interviews and generates adaptive follow-up questions
when inputs are incomplete, ambiguous, or lacking boundary parameters.
"""
from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from core.models import Stakeholder


class StakeholderInteractionAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="StakeholderInteractionAgent",
            role="Stakeholder Interaction & Adaptive Interviewing",
            description="Conducts role-specific stakeholder interviews and generates adaptive follow-up inquiries."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyzes stakeholder statements and injects targeted follow-ups
        to resolve missing technical, compliance, or SLA parameters.
        """
        stakeholders: List[Stakeholder] = state.get("stakeholders", [])
        follow_ups = []

        for sh in stakeholders:
            self.log_event("INTERVIEW_ANALYSIS", f"Analyzing statements from {sh.name} ({sh.role})", sh.id)

            for statement in sh.raw_inputs:
                statement_lower = statement.lower()

                # Rule 1: Check for unquantified speed/latency
                if ("fast" in statement_lower or "instant" in statement_lower or "low latency" in statement_lower) and not any(unit in statement_lower for unit in ["ms", "millisecond", "second", "s"]):
                    question = f"For requirement statement '{statement[:40]}...', what is the precise SLA target (e.g. 99th percentile under 200ms)?"
                    follow_ups.append({"stakeholder_id": sh.id, "stakeholder_role": sh.role, "question": question, "trigger": "Unquantified performance SLA"})
                    sh.adaptive_answers[question] = "Target 99th percentile response time must not exceed 250ms at peak 5,000 TPS."

                # Rule 2: Check for unquantified transaction limits
                if "limit" in statement_lower and not any(char in statement_lower for char in ["$", "usd", "inr", "eur", "amount", "tier"]):
                    question = f"What are the specific currency threshold bands for stepped-up authentication or managerial sign-off?"
                    follow_ups.append({"stakeholder_id": sh.id, "stakeholder_role": sh.role, "question": question, "trigger": "Missing transaction thresholds"})
                    sh.adaptive_answers[question] = "Transactions > $10,000 require biometric MFA; > $50,000 require dual-officer Maker-Checker authorization."

                # Rule 3: Check for data deletion vs retention compliance
                if "delete" in statement_lower or "erasure" in statement_lower or "forget" in statement_lower:
                    question = f"How should customer data deletion reconcile with mandatory 5-year AML regulatory retention policies?"
                    follow_ups.append({"stakeholder_id": sh.id, "stakeholder_role": sh.role, "question": question, "trigger": "Regulatory retention conflict probe"})
                    sh.adaptive_answers[question] = "Personal marketing data is erased immediately; financial transactional ledgers are cryptographically archived for 5 years per AML rules."

        state["stakeholder_follow_ups"] = follow_ups
        self.log_event("INTERVIEWS_COMPLETE", f"Generated {len(follow_ups)} adaptive clarification probes across {len(stakeholders)} stakeholders.")
        return state
