"""
Classification Agent.
Performs multi-label classification of requirements across 13 critical financial dimensions:
Business, Functional, Security, Privacy, Regulatory, Performance, Availability,
Auditability, Data Management, Integration, Usability, Operational, and Infrastructure.
"""

from typing import Dict, Any, List
import re
from agents.base_agent import BaseAgent
from core.models import Requirement, RequirementCategory


class ClassificationAgent(BaseAgent):
    TAXONOMY_KEYWORDS = {
        RequirementCategory.SECURITY.value: [
            "encrypt", "cipher", "tls", "aes", "hsm", "mfa", "tokenization", "firewall",
            "vulnerability", "auth", "zero-trust", "credential", "penetration", "threat", "signature"
        ],
        RequirementCategory.PRIVACY.value: [
            "pii", "privacy", "gdpr", "consent", "erasure", "pseudonymization", "anonymization",
            "personal data", "dpo", "dpia", "right to be forgotten"
        ],
        RequirementCategory.REGULATORY.value: [
            "pci", "sox", "basel", "rbi", "fatf", "aml", "kyc", "sanctions", "compliance",
            "legal", "statutory", "mandate", "regulator", "sod", "segregation of duties"
        ],
        RequirementCategory.PERFORMANCE.value: [
            "latency", "throughput", "tps", "response time", "concurrency", "scalability",
            "benchmark", "load", "stress", "millisecond", "ms", "sub-second"
        ],
        RequirementCategory.AVAILABILITY.value: [
            "uptime", "sla", "redundancy", "failover", "disaster recovery", "rpo", "rto",
            "high availability", "resilience", "99.99", "fault tolerance"
        ],
        RequirementCategory.AUDITABILITY.value: [
            "audit", "log", "trail", "traceability", "siem", "tamper-evident", "ntp",
            "immutable", "retention", "ledger", "event tracking"
        ],
        RequirementCategory.DATA_MANAGEMENT.value: [
            "database", "schema", "storage", "archival", "lineage", "purge", "reconciliation",
            "etl", "data quality", "cleansing", "aggregation"
        ],
        RequirementCategory.INTEGRATION.value: [
            "api", "webhook", "rest", "grpc", "legacy", "core banking", "swift", "neft",
            "rtgs", "gateway", "middleware", "endpoint"
        ],
        RequirementCategory.USABILITY.value: [
            "ui", "ux", "accessibility", "wcag", "interface", "mobile", "screen",
            "user journey", "intuitive", "portal", "dashboard"
        ],
        RequirementCategory.OPERATIONAL.value: [
            "maintenance", "backup", "patch", "monitoring", "prometheus", "grafana",
            "health check", "runbook", "alert", "incident response"
        ],
        RequirementCategory.BUSINESS.value: [
            "revenue", "profit", "customer acquisition", "churn", "business goal",
            "market share", "loan volume", "roi", "commercial", "origination"
        ],
        RequirementCategory.FUNCTIONAL.value: [
            "user can", "system shall allow", "calculate", "process", "generate",
            "validate", "submit", "approve", "notify", "workflow", "rule"
        ]
    }

    def __init__(self):
        super().__init__(
            name="ClassificationAgent",
            role="Multi-Dimensional Taxonomy Classifier",
            description="Applies multi-label classification to requirements across 13 software and financial categories."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])

        for req in requirements:
            text = (req.statement + " " + req.business_justification).lower()
            assigned_categories = []

            for category, keywords in self.TAXONOMY_KEYWORDS.items():
                if any(re.search(r"\b" + re.escape(kw) + r"\b", text) for kw in keywords):
                    assigned_categories.append(category)

            # Fallbacks: Every requirement has at least Business or Functional classification
            if not assigned_categories:
                if req.id.startswith("FR"):
                    assigned_categories.append(RequirementCategory.FUNCTIONAL.value)
                else:
                    assigned_categories.append(RequirementCategory.BUSINESS.value)

            req.categories = list(set(assigned_categories))
            self.log_event("CLASSIFIED", f"{req.id} classified into: {req.categories}", req.id)

        self.log_event("CLASSIFICATION_COMPLETE", f"Classified {len(requirements)} requirements across taxonomy.")
        return state
