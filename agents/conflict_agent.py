"""
Conflict & Contradiction Detection Agent.
Identifies logical contradictions, duplication, and competing trade-offs between requirements
(e.g. Privacy Erasure vs Regulatory Retention, Sub-second Latency vs Deep Cryptographic Verification).
"""

from typing import Dict, Any, List
import uuid
from agents.base_agent import BaseAgent
from core.models import Requirement, ConflictIssue


class ConflictDetectionAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ConflictDetectionAgent",
            role="Contradiction & Semantic Conflict Detector",
            description="Detects contradictions, duplication, and architectural trade-offs across requirements."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        conflict_issues: List[ConflictIssue] = []

        n = len(requirements)
        for i in range(n):
            for j in range(i + 1, n):
                r1 = requirements[i]
                r2 = requirements[j]
                t1 = r1.statement.lower()
                t2 = r2.statement.lower()

                # Conflict Archetype 1: Privacy Erasure vs Regulatory Ledger Retention
                is_r1_erasure = any(w in t1 for w in ["erase", "delete", "purge", "forget", "right to erasure"])
                is_r2_retention = any(w in t2 for w in ["retain", "keep", "store for 5 years", "audit trail forever", "immutable log", "ledger"])
                is_r2_erasure = any(w in t2 for w in ["erase", "delete", "purge", "forget", "right to erasure"])
                is_r1_retention = any(w in t1 for w in ["retain", "keep", "store for 5 years", "audit trail forever", "immutable log", "ledger"])

                if (is_r1_erasure and is_r2_retention) or (is_r2_erasure and is_r1_retention):
                    issue = ConflictIssue(
                        id=f"CONF-{uuid.uuid4().hex[:6].upper()}",
                        requirement_id_1=r1.id,
                        requirement_id_2=r2.id,
                        conflict_type="Regulatory vs Privacy Contradiction",
                        description=f"Direct conflict between data erasure mandate in {r1.id} and immutable statutory retention mandate in {r2.id}.",
                        severity="HIGH",
                        resolution_options=[
                            "Adopt Cryptographic Erasure: Shred user's individual decryption key while keeping pseudonymized transaction hash in financial ledger.",
                            "Segregate PII marketing data (erased immediately) from core financial transaction ledgers (retained 5 years per AML laws).",
                            "Escalate to Compliance Officer for binding jurisdictional sign-off."
                        ],
                        status="OPEN"
                    )
                    conflict_issues.append(issue)
                    self.log_event("CONFLICT_DETECTED", f"Conflict between {r1.id} and {r2.id} (Erasure vs Retention)", r1.id)

                # Conflict Archetype 2: Extreme Latency (<100ms) vs Heavy Synchronous Cryptography/HSM
                is_r1_fast = any(w in t1 for w in ["under 50ms", "under 100ms", "instantaneous", "sub-second", "ultra-low latency"])
                is_r2_heavy = any(w in t2 for w in ["hsm signature", "synchronous multi-factor", "deep neural fraud screening", "maker-checker approval"])
                is_r2_fast = any(w in t2 for w in ["under 50ms", "under 100ms", "instantaneous", "sub-second", "ultra-low latency"])
                is_r1_heavy = any(w in t1 for w in ["hsm signature", "synchronous multi-factor", "deep neural fraud screening", "maker-checker approval"])

                if (is_r1_fast and is_r2_heavy) or (is_r2_fast and is_r1_heavy):
                    issue = ConflictIssue(
                        id=f"CONF-{uuid.uuid4().hex[:6].upper()}",
                        requirement_id_1=r1.id,
                        requirement_id_2=r2.id,
                        conflict_type="Performance vs Security Architecture Conflict",
                        description=f"Sub-second latency SLA in {r1.id if is_r1_fast else r2.id} is endangered by synchronous multi-step security checks in {r2.id if is_r1_fast else r1.id}.",
                        severity="MEDIUM",
                        resolution_options=[
                            "Decouple architecture: Perform instant tokenized authorization synchronously, run deep fraud analytics in async stream.",
                            "Cache verified public key infrastructure certificates in memory with 60-second TTL."
                        ],
                        status="OPEN"
                    )
                    conflict_issues.append(issue)
                    self.log_event("CONFLICT_DETECTED", f"Latency vs Security trade-off between {r1.id} and {r2.id}", r1.id)

                # Conflict Archetype 3: Direct Semantic Duplication
                words1 = set(t1.split())
                words2 = set(t2.split())
                jaccard = len(words1.intersection(words2)) / max(1, len(words1.union(words2)))
                if jaccard > 0.65:
                    issue = ConflictIssue(
                        id=f"CONF-{uuid.uuid4().hex[:6].upper()}",
                        requirement_id_1=r1.id,
                        requirement_id_2=r2.id,
                        conflict_type="Semantic Duplication",
                        description=f"{r1.id} and {r2.id} represent redundant requirement statements from different stakeholders.",
                        severity="LOW",
                        resolution_options=[
                            f"Merge into primary requirement {r1.id} and list {r2.source_stakeholder} as co-sponsor.",
                            f"Deprecate duplicate requirement {r2.id}."
                        ],
                        status="RESOLVED_AUTO"
                    )
                    conflict_issues.append(issue)

        state["conflict_issues"] = conflict_issues
        self.log_event("CONFLICT_SCAN_DONE", f"Scanned pairwise requirements: Identified {len(conflict_issues)} conflicts.")
        return state
