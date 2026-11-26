"""
Risk Analysis Agent.
Quantifies business, cyber, operational, and regulatory risks for each requirement.
Computes Likelihood x Impact = Risk Score (1-25) and assigns actionable mitigation strategies.
"""

from typing import Dict, Any, List
import uuid
from agents.base_agent import BaseAgent
from core.models import Requirement, RiskItem, RiskLevel


class RiskAnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="RiskAnalysisAgent",
            role="Quantitative Risk Assessment Analyst",
            description="Assesses financial, cyber, compliance, and operational risks across requirements."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        risk_items: List[RiskItem] = []

        for req in requirements:
            text = (req.statement + " " + " ".join(req.categories)).lower()

            # Baseline metrics
            likelihood = 2
            impact = 3
            category = "Operational"
            title = f"Operational Failure in {req.id}"
            mitigation = "Implement standard unit, integration, and user-acceptance test suites with telemetry alerting."
            owner = "Lead Software Engineer"

            if any(w in text for w in ["card", "pan", "payment", "fund", "wire", "transfer", "disbursement"]):
                category = "Financial / Transactional"
                title = f"Fraudulent Transaction or Fund Leakage in {req.id}"
                likelihood = 3
                impact = 5
                mitigation = "Implement real-time transaction anomaly monitoring, velocity limiters, and dual-control Maker-Checker approvals."
                owner = "Head of Fraud Risk & Chief Risk Officer"

            elif any(w in text for w in ["kyc", "aml", "sanction", "watchlist", "pep"]):
                category = "Regulatory Compliance"
                title = f"Regulatory Non-Compliance Penalty for {req.id}"
                likelihood = 2
                impact = 5
                mitigation = "Deploy automated daily sanctioned entity list synchronizations and maintain immutable audit log of screening hits."
                owner = "Chief Compliance Officer"

            elif any(w in text for w in ["pii", "privacy", "gdpr", "breach", "leak", "unreadable", "aes"]):
                category = "Cybersecurity / Data Breach"
                title = f"Sensitive Data Exposure Breach in {req.id}"
                likelihood = 3
                impact = 5
                mitigation = "Apply hardware-level AES-256 encryption, database field tokenization, zero-trust network policies, and quarterly penetration testing."
                owner = "Chief Information Security Officer (CISO)"

            elif any(w in text for w in ["latency", "throughput", "tps", "uptime", "failover"]):
                category = "System Availability / Resilience"
                title = f"System Outage or SLA Breach in {req.id}"
                likelihood = 3
                impact = 4
                mitigation = "Multi-region active-active deployment, automatic Kubernetes pod autoscaling, circuit breakers, and chaos engineering testing."
                owner = "Site Reliability Engineering (SRE) Lead"

            risk_score = likelihood * impact

            if risk_score >= 16:
                req.risk_level = RiskLevel.CRITICAL.value
            elif risk_score >= 12:
                req.risk_level = RiskLevel.HIGH.value
            elif risk_score >= 6:
                req.risk_level = RiskLevel.MEDIUM.value
            else:
                req.risk_level = RiskLevel.LOW.value

            risk_item = RiskItem(
                id=f"RSK-{uuid.uuid4().hex[:6].upper()}",
                requirement_id=req.id,
                title=title,
                category=category,
                likelihood=likelihood,
                impact=impact,
                risk_score=risk_score,
                mitigation_strategy=mitigation,
                owner_role=owner
            )
            risk_items.append(risk_item)
            self.log_event("RISK_ASSESSED", f"Assessed {req.id}: {category} Risk Score {risk_score}/25 ({req.risk_level})", req.id)

        state["risk_items"] = risk_items
        self.log_event("RISK_ASSESSMENT_DONE", f"Assessed risks for {len(requirements)} requirements.")
        return state
