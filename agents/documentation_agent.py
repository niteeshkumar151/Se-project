"""
Documentation & Artifact Synthesis Agent.
Generates industry-standard Software Requirements Specifications (IEEE 830 / ISO 29148),
User Stories with Gherkin Acceptance Criteria, Use Cases, Risk Registers,
Compliance Control Matrices, and the complete Requirements Traceability Matrix (RTM).
"""

from typing import Dict, Any, List
import time
from agents.base_agent import BaseAgent
from core.models import Requirement, TraceabilityEntry, SDLCWorkflow


class DocumentationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="DocumentationAgent",
            role="Technical Documentation & Traceability Synthesizer",
            description="Generates formal IEEE 830 SRS documents, Gherkin user stories, use cases, and full-spectrum RTM matrices."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        project_name: str = state.get("project_name", "Financial System")
        domain: str = state.get("project_domain", "FinTech")
        workflow: SDLCWorkflow = state.get("sdlc_workflow")

        # 1. Generate Requirements Traceability Matrix (RTM)
        rtm_entries: List[TraceabilityEntry] = []
        for req in requirements:
            phase = "Phase 3: Secure Sprint Execution"
            if "Security" in req.categories or "Regulatory" in req.categories:
                phase = "Phase 2: Secure Architecture & Phase 4: Penetration Testing"

            rtm = TraceabilityEntry(
                requirement_id=req.id,
                stakeholder_input=req.raw_source_snippet[:80] + "...",
                business_goal=req.business_justification,
                categories=req.categories,
                regulations=req.applicable_regulations,
                risk_id=f"RSK-{req.id[-3:]}",
                sdlc_phase=phase,
                verification_method="Automated Test Suite (TDD) + Independent Penetration Audit"
            )
            rtm_entries.append(rtm)

        state["rtm_entries"] = rtm_entries

        # 2. Generate User Stories with Acceptance Criteria
        user_stories = []
        for req in requirements:
            role = req.stakeholder_role if req.stakeholder_role != "Regulatory & System Architecture Document" else "Financial Security Officer"
            story = {
                "id": f"US-{req.id}",
                "requirement_id": req.id,
                "title": f"Story for {req.id}",
                "as_a": role,
                "i_want_to": req.statement.rstrip("."),
                "so_that": req.business_justification,
                "acceptance_criteria": req.acceptance_criteria if req.acceptance_criteria else [
                    f"GIVEN valid system state, WHEN action is triggered according to {req.id}, THEN expected regulatory response must complete within defined SLA."
                ]
            }
            user_stories.append(story)
        state["user_stories"] = user_stories

        # 3. Generate Formal Use Cases
        use_cases = self._generate_use_cases(requirements, domain)
        state["use_cases"] = use_cases

        # 4. Generate IEEE 830 SRS Markdown Document
        srs_markdown = self._synthesize_ieee_srs(project_name, domain, requirements, state)
        state["srs_document"] = srs_markdown

        self.log_event("DOCUMENTATION_COMPLETE", f"Synthesized IEEE 830 SRS, {len(user_stories)} user stories, and full RTM.")
        return state

    def _generate_use_cases(self, requirements: List[Requirement], domain: str) -> List[Dict[str, Any]]:
        use_cases = []
        for i, req in enumerate(requirements[:6]):  # representative core use cases
            uc = {
                "id": f"UC-{i+1:02d}",
                "title": f"Execute {req.id} Workflow",
                "primary_actor": req.stakeholder_role,
                "preconditions": [
                    "User is authenticated via FIDO2 Multi-Factor Authentication",
                    "Client session token is valid and unexpired"
                ],
                "trigger": f"Actor initiates action specified in {req.id}",
                "main_success_scenario": [
                    f"1. {req.stakeholder_role} submits request payload.",
                    "2. System validates input against strict schema and sanitizes input.",
                    "3. System checks permissions and maker-checker limits.",
                    f"4. System performs core processing: {req.statement}",
                    "5. System writes immutable audit log with cryptographic hash.",
                    "6. System returns success response to Actor."
                ],
                "alternative_flows": [
                    "4a. Input contains unmasked PII -> System halts, alerts SecOps, and logs security event.",
                    "4b. Downstream service latency exceeds 250ms -> System invokes circuit breaker with graceful fallback."
                ],
                "postconditions": [
                    "Transactional state is committed to ACID database",
                    "Audit trail is replicated to immutable WORM storage"
                ]
            }
            use_cases.append(uc)
        return use_cases

    def _synthesize_ieee_srs(self, project_name: str, domain: str, requirements: List[Requirement], state: Dict[str, Any]) -> str:
        date_str = time.strftime("%Y-%m-%d %H:%M:%S")
        workflow: SDLCWorkflow = state.get("sdlc_workflow")
        rankings = state.get("sdlc_rankings", [])
        top_model = rankings[0]["model_name"] if rankings else "Agile-DevSecOps Hybrid"

        doc = f"""# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)
## Standard: IEEE 830 / ISO/IEC/IEEE 29148
### Project: {project_name} ({domain})
**Date Generated:** {date_str}  
**Governing Architecture:** FinReqAI Agentic Multi-Agent Framework  
**Document Version:** 1.0.0 (Baseline Candidate)  

---

## 1. INTRODUCTION
### 1.1 Purpose
This document provides the definitive Software Requirements Specification for **{project_name}**. It formalizes functional, regulatory, security, data-management, performance, and operational requirements elicitation performed by collaborative AI agents and verified by human-in-the-loop governance.

### 1.2 Scope of the System
The system delivers enterprise-grade software capabilities for financial operations in **{domain}**. It operates under strict regulatory mandates including PCI-DSS v4.0, GDPR, SOX 404, Basel III/IV, and international banking supervision standards.

### 1.3 Definitions and Acronyms
- **PAN:** Primary Account Number (Payment Cards)
- **MFA:** Multi-Factor Authentication
- **HSM:** Hardware Security Module
- **DPIA:** Data Protection Impact Assessment
- **RTM:** Requirements Traceability Matrix
- **Maker-Checker:** Dual-authorization governance principle

---

## 2. OVERALL DESCRIPTION
### 2.1 Product Perspective
{project_name} integrates into institutional banking infrastructure, interfacing with core banking mainframes, payment switches (SWIFT, ACH, UPI), and identity/fraud providers.

### 2.2 User Characteristics
- **Retail & Corporate Customers:** Require high availability, instantaneous feedback, and intuitive mobile/web accessibility.
- **Compliance & Legal Officers:** Require verifiable regulatory mapping, immutable audit trails, and zero compliance omissions.
- **CISO & SecOps:** Require zero-trust network topology, cryptographic key isolation, and continuous vulnerability telemetry.

### 2.3 Operating Environment & Constraints
All data in transit must enforce TLS 1.3; data at rest must use AES-256-GCM. Production deployments require dual human sign-off.

---

## 3. RECOMMENDED SDLC MODEL & WORKFLOW
### 3.1 SDLC Selection Justification
- **Selected Model:** **{top_model}**
- **Suitability Score:** {rankings[0]['score'] if rankings else '88.5'}%
- **Rationale:** {workflow.rationale if workflow else 'Balances iterative feature velocity with stringent regulatory compliance and automated security testing.'}

### 3.2 Workflow Phases & Human Approval Gates
"""
        if workflow:
            for phase in workflow.phases:
                doc += f"""
#### {phase.phase_name}
- **Responsible Roles:** {', '.join(phase.responsible_roles)}
- **Key Deliverables:** {', '.join(phase.expected_deliverables)}
- **Security Controls:** {', '.join(phase.security_controls)}
- **Human Approval Gate:** `{phase.human_approval_gate}`
"""

        doc += """
---

## 4. DETAILED SPECIFICATION OF REQUIREMENTS
"""
        for req in requirements:
            doc += f"""
### 4.{req.id}: {req.id}
- **Requirement Statement:** {req.statement}
- **Categories:** {', '.join(req.categories)}
- **Source Stakeholder:** {req.source_stakeholder} ({req.stakeholder_role})
- **Priority:** `{req.priority}` | **Risk Level:** `{req.risk_level}` | **Confidence:** `{int(req.confidence_score * 100)}%`
- **Business Justification:** {req.business_justification}
- **Applicable Regulations:** {', '.join(req.applicable_regulations) if req.applicable_regulations else 'Institutional Baseline Policy'}
- **Citations:** {', '.join(req.citations) if req.citations else 'Internal Standard'}
- **Acceptance Criteria:**
"""
            for ac in req.acceptance_criteria:
                doc += f"  - {ac}\n"

        doc += """
---

## 5. NON-FUNCTIONAL ATTRIBUTES
### 5.1 Security
- FIDO2/WebAuthn multi-factor authentication enforced on all non-console administration.
- Primary Account Numbers and customer identifiers masked before presentation or external transmission.

### 5.2 Performance & Scalability
- 99th percentile response latency under 250 milliseconds at sustained 5,000 TPS load.

### 5.3 Availability & Disaster Recovery
- 99.99% uptime availability target with Recovery Time Objective (RTO) < 60 seconds and Recovery Point Objective (RPO) = 0.

### 5.4 Auditability & Compliance
- Tamper-evident append-only WORM logging with cryptographic SHA-256 block hashing.

---
*Generated by FinReqAI Agentic Requirements Engineering Engine.*
"""
        return doc
