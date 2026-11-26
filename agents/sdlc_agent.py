"""
SDLC Selection & Workflow Generation Agent.
Determines the optimal Software Development Life Cycle model for financial projects
and synthesizes a customized governance workflow with phases, roles, gates, and controls.
"""

from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from core.models import SDLCWorkflow, SDLCPhase, Requirement
from engine.sdlc_recommender import SDLCRecommender


class SDLCSelectionAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SDLCSelectionAgent",
            role="SDLC Governance & Process Engineering Specialist",
            description="Recommends appropriate SDLC models using MCDA and generates project-specific SDLC execution workflows."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        domain: str = state.get("project_domain", "Digital Banking")

        # 1. Derive 13 Decision Factors dynamically from requirements & domain
        factors = self._derive_decision_factors(requirements, domain)
        state["sdlc_factors"] = factors

        # 2. Evaluate SDLC Models
        rankings = SDLCRecommender.evaluate_project(factors)
        state["sdlc_rankings"] = rankings
        top_model = rankings[0]

        self.log_event("SDLC_EVALUATED", f"Selected {top_model['model_name']} with {top_model['score']}% suitability score.")

        # 3. Generate Project-Specific SDLC Workflow
        workflow = self._generate_workflow(top_model["model_name"], top_model["score"], top_model["rationale"], domain)
        state["sdlc_workflow"] = workflow

        self.log_event("WORKFLOW_GENERATED", f"Generated 5-phase customized SDLC workflow for {domain}.")
        return state

    def _derive_decision_factors(self, requirements: List[Requirement], domain: str) -> Dict[str, float]:
        """Dynamically computes 1-5 factor scores from requirement attributes."""
        has_critical_risks = any(r.risk_level == "CRITICAL" for r in requirements)
        has_strict_compliance = any(len(r.applicable_regulations) > 0 for r in requirements)
        has_high_security = any("Security" in cat for r in requirements for cat in r.categories)
        has_performance = any("Performance" in cat for r in requirements for cat in r.categories)

        # Base scores tailored to financial sector
        factors = {
            "requirement_stability": 3.8,
            "regulatory_criticality": 4.8 if has_strict_compliance else 4.0,
            "security_risk": 4.9 if (has_high_security or has_critical_risks) else 4.2,
            "project_complexity": 4.4,
            "system_size": 4.1,
            "legacy_dependence": 3.6,
            "frequency_of_change": 4.0,
            "continuous_delivery_need": 4.6,
            "stakeholder_availability": 4.3,
            "documentation_rigor": 4.9,
            "need_for_formal_verification": 4.2 if has_critical_risks else 3.5,
            "consequence_of_failure": 4.9 if has_critical_risks else 4.1,
            "budget_schedule_flexibility": 3.2
        }

        if "Fraud" in domain or "Payment" in domain:
            factors["security_risk"] = 5.0
            factors["continuous_delivery_need"] = 4.9
            factors["consequence_of_failure"] = 5.0

        return factors

    def _generate_workflow(self, model_name: str, score: float, rationale: str, domain: str) -> SDLCWorkflow:
        phases = [
            SDLCPhase(
                phase_name="Phase 1: Inception & Regulatory Alignment",
                sequence=1,
                activities=[
                    "Stakeholder requirement elicitation and PII masking",
                    "Authoritative regulatory cross-referencing (PCI-DSS / GDPR / Basel)",
                    "Initial STRIDE threat modeling & data classification",
                    "Architectural feasibility study & legacy core-banking interface mapping"
                ],
                responsible_roles=["Lead Business Analyst", "Compliance Officer", "Chief Information Security Officer (CISO)"],
                expected_deliverables=["Approved Software Requirements Specification (SRS)", "Regulatory Compliance Matrix", "Initial Risk Register"],
                security_controls=["Data Protection Impact Assessment (DPIA)", "Automated PII Sanitization Checklist"],
                testing_requirements=["Requirements Ambiguity & Testability Inspection", "Formal Traceability Verification"],
                compliance_checkpoints=["Sign-off by Chief Compliance Officer (CCO) on statutory obligations"],
                entry_criteria=["Project charter approved by Executive Steering Committee"],
                exit_criteria=["Zero unmapped regulatory clauses", "Formal baseline approval in governance board"],
                human_approval_gate="Gate 1: Business & Compliance Formal Sign-off"
            ),
            SDLCPhase(
                phase_name="Phase 2: Secure Architecture & System Design",
                sequence=2,
                activities=[
                    "High-level microservice & event-driven architecture specification",
                    "Zero-Trust boundary definition & HSM key management topology",
                    "API contract definition (OpenAPI 3.1 & gRPC proto definitions)",
                    "Database schema design with field-level AES-256-GCM encryption & tokenization"
                ],
                responsible_roles=["Chief Architect", "Security Engineer", "Lead Data Architect"],
                expected_deliverables=["System Architecture Document (SAD)", "Threat Model Matrix", "API & Schema Specifications"],
                security_controls=["HSM key lifecycle policy review", "Zero-Trust network segmentation rules"],
                testing_requirements=["Architecture vulnerability simulation", "Cryptographic performance benchmarking"],
                compliance_checkpoints=["Data lineage and immutable audit logging validation"],
                entry_criteria=["Gate 1 formal sign-off"],
                exit_criteria=["Architectural review board approval", "Cryptographic architecture verification"],
                human_approval_gate="Gate 2: Architecture Review Board (ARB) & CISO Approval"
            ),
            SDLCPhase(
                phase_name="Phase 3: Iterative Secure Sprint Execution (DevSecOps)",
                sequence=3,
                activities=[
                    "2-week sprints with test-driven development (TDD)",
                    "Automated SAST (Static Application Security Testing) on git commit",
                    "Software Bill of Materials (SBOM) and dependency vulnerability scanning",
                    "Continuous container image signing with Cosign / Sigstore"
                ],
                responsible_roles=["Full-Stack Software Engineers", "SecOps Engineer", "Scrum Master"],
                expected_deliverables=["Signed container images", "Unit test suite with >85% branch coverage", "SAST / Dependency scan reports"],
                security_controls=["Automated PR blocking on High/Critical CVEs", "Zero hardcoded credentials check (git-secrets)"],
                testing_requirements=["Unit tests", "Component integration tests", "Mock core-banking service tests"],
                compliance_checkpoints=["Automated audit logging of every commit and CI/CD pipeline execution"],
                entry_criteria=["Gate 2 formal sign-off"],
                exit_criteria=["100% pass on security regression test suite", "Clean vulnerability scan report"],
                human_approval_gate="Gate 3: Sprint Review & SecOps Release Approval"
            ),
            SDLCPhase(
                phase_name="Phase 4: Comprehensive Verification, Penetration Testing & UAT",
                sequence=4,
                activities=[
                    "Dynamic Application Security Testing (DAST) & IAST in staging",
                    "Independent Third-Party Ethical Hacking & Red Team Penetration Testing",
                    "High-load stress testing (10,000 TPS) & Chaos Engineering resilience drills",
                    "End-to-end User Acceptance Testing (UAT) with financial business teams"
                ],
                responsible_roles=["Independent QA Team", "External CREST Penetration Testers", "Business Operations Lead"],
                expected_deliverables=["Penetration Testing Final Report", "Load & Stress Test Benchmark Report", "UAT Sign-off Certificate"],
                security_controls=["Zero Critical or High severity vulnerabilities allowed in production build", "TLS 1.3 cipher suite validation"],
                testing_requirements=["Full RTM regression coverage", "Failover and Disaster Recovery (DR) rehearsal (RTO < 60s)"],
                compliance_checkpoints=["External auditor pre-flight audit for regulatory filing"],
                entry_criteria=["All sprint release artifacts passing Gate 3"],
                exit_criteria=["Clean pen-test remediation certificate", "100% UAT test scenarios verified"],
                human_approval_gate="Gate 4: CISO & Operations Lead Production Readiness Sign-off"
            ),
            SDLCPhase(
                phase_name="Phase 5: Governed Deployment & Continuous Telemetry",
                sequence=5,
                activities=[
                    "Canary deployment with automated progressive traffic shifting (5% -> 25% -> 100%)",
                    "Real-time transaction anomaly telemetry and SIEM integration",
                    "Automated Maker-Checker dual control verification in production",
                    "Disaster recovery synchronization and continuous audit trail archival"
                ],
                responsible_roles=["Release Manager", "Site Reliability Engineer (SRE)", "SOC Analyst"],
                expected_deliverables=["Production Deployment Manifest", "Live Telemetry Dashboard", "Immutable Audit Verification Log"],
                security_controls=["Tamper-evident WORM (Write Once Read Many) log storage", "Automated roll-back on error rate > 0.05%"],
                testing_requirements=["Synthetic heartbeat probes", "End-to-end synthetic payment transaction test"],
                compliance_checkpoints=["Regulatory notification filing (if required by central bank / supervisory body)"],
                entry_criteria=["Gate 4 signed production release certificate"],
                exit_criteria=["Stable operation with zero unhandled exceptions for 72 hours"],
                human_approval_gate="Gate 5: Change Advisory Board (CAB) & Final Production Sign-off"
            )
        ]

        rules = [
            "Maker-Checker Authorization: No single operator can both develop/commit code and approve production deployment.",
            "Immutable Traceability: Every deployed line of code must map to a Jira Requirement ID and an approved Regulatory Control.",
            "Continuous Auditing: All access to production financial data must be logged to a centralized SIEM with WORM storage."
        ]

        return SDLCWorkflow(
            model_name=model_name,
            rationale=rationale,
            overall_suitability_score=score,
            phases=phases,
            key_governance_rules=rules
        )
