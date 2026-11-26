"""
Clarification & Ambiguity Analysis Agent.
Detects vague terminology, passive voice, missing thresholds, lack of testability,
and missing exception boundaries in requirement statements.
"""

from typing import Dict, Any, List
import uuid
from agents.base_agent import BaseAgent
from core.models import Requirement, AmbiguityIssue


class ClarificationAgent(BaseAgent):
    VAGUE_TERMS = {
        "user-friendly": ("Subjective Usability", "Replace with quantitative metric: e.g. SUS score > 85 or task completion within 3 clicks."),
        "fast": ("Unspecified Latency SLA", "Specify exact percentile response latency (e.g., p99 < 200ms)."),
        "instant": ("Unrealistic / Unbounded Timing", "Clarify synchronous vs asynchronous SLA (e.g., immediate ACK + async settlement within 3s)."),
        "adequate": ("Ambiguous Adequacy", "Define exact capacity, redundancy factor (e.g. N+1), or coverage target."),
        "seamless": ("Vague Integration", "Specify API protocol (REST/gRPC), payload schema, and error-handling retry policies."),
        "robust": ("Undefined Resilience", "Define MTTD (Mean Time to Detect) < 30s and MTTR (Mean Time to Recover) < 5 min with zero data loss."),
        "secure": ("Broad Security Claim", "Specify exact standard: e.g. TLS 1.3 in-transit, AES-256 at-rest, and OWASP ASVS Level 3 controls."),
        "flexible": ("Unbounded Extensibility", "Specify exact extension mechanism (e.g. plugin architecture, webhook subscriptions).")
    }

    def __init__(self):
        super().__init__(
            name="ClarificationAgent",
            role="Ambiguity & Testability Inspector",
            description="Detects ambiguous, untestable, or incomplete requirement formulations and proposes precise clarifications."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        ambiguity_issues: List[AmbiguityIssue] = []

        for req in requirements:
            text_lower = req.statement.lower()

            # 1. Check for vague words
            for term, (issue_type, remedy) in self.VAGUE_TERMS.items():
                if term in text_lower:
                    issue = AmbiguityIssue(
                        id=f"AMB-{uuid.uuid4().hex[:6].upper()}",
                        requirement_id=req.id,
                        text_snippet=term,
                        issue_type=issue_type,
                        reason=f"Requirement contains subjective or unquantified term '{term}' which is untestable in validation phase.",
                        suggested_clarification=remedy,
                        status="RESOLVED_AUTO"
                    )
                    ambiguity_issues.append(issue)
                    self.log_event("AMBIGUITY_DETECTED", f"Flagged '{term}' in {req.id} ({issue_type})", req.id)
                    # Automatically refine statement if possible
                    req.statement = req.statement.replace(term, f"{term} [Clarification Mandated: {remedy}]")

            # 2. Check for passive voice without actor
            if ("shall be" in text_lower or "should be" in text_lower) and not any(actor in text_lower for actor in ["system", "user", "officer", "service", "engine", "admin", "agent"]):
                issue = AmbiguityIssue(
                    id=f"AMB-{uuid.uuid4().hex[:6].upper()}",
                    requirement_id=req.id,
                    text_snippet="Passive Construction",
                    issue_type="Missing Responsible Actor",
                    reason="Requirement statement lacks explicit responsible subject/actor.",
                    suggested_clarification="Rephrase to active voice: 'The System shall...' or 'The Authorized Officer shall...'",
                    status="OPEN"
                )
                ambiguity_issues.append(issue)

            # 3. Check for missing boundary or error conditions
            if ("when" in text_lower or "if" in text_lower) and "otherwise" not in text_lower and "else" not in text_lower and "fails" not in text_lower:
                req.assumptions.append("Exceptional failure state assumes fallback to safe default queue or user alert.")

        state["ambiguity_issues"] = ambiguity_issues
        self.log_event("AMBIGUITY_SCAN_DONE", f"Identified {len(ambiguity_issues)} ambiguity issues across {len(requirements)} requirements.")
        return state
