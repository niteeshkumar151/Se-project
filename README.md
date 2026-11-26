# FinReqAI — Agentic AI Requirements Engineering & SDLC Governance Platform

**FinReqAI** is an autonomous, multi-agent AI system specifically designed for automated requirement gathering, multi-dimensional analysis, regulatory compliance grounding, and Software Development Life Cycle (SDLC) identification in the **financial sector**.

Built in response to the rigorous demands of financial software development, FinReqAI addresses the core challenges of manual requirements engineering: requirement ambiguity, regulatory omissions, security vulnerabilities, conflicting stakeholder expectations, and unsuitable SDLC choices.

---

## 🏛 System Architecture & The 12-Agent Fleet

FinReqAI employs a collaborative blackboard architecture where 12 specialized AI agents coordinate execution, maintain cryptographic audit trails, and enforce Human-in-the-Loop (HITL) checkpoints.

```mermaid
flowchart TD
    In[Unstructured Inputs: Transcripts, Policies, Specs] --> San[Security & PII Sanitizer: Mask Card PAN, SSN, Accounts]
    San --> Coord[Coordinator Agent: Orchestrator]

    subgraph AgentFleet [Specialized Multi-Agent Fleet]
        Coord --> SH[1. Stakeholder Interaction Agent: Adaptive Probing]
        SH --> Ext[2. Requirement Extraction Agent: Atomic Parsing]
        Ext --> Clar[3. Clarification Agent: Ambiguity & Metric Refinement]
        Clar --> Cls[4. Classification Agent: 13-Dimensional Multi-Label]
        Cls --> Conf[5. Conflict Detection Agent: Erasure vs Retention, Speed vs Security]
        Conf --> Reg[6. Compliance Agent: Grounded RAG to PCI-DSS, GDPR, SOX, Basel]
        Reg --> Sec[7. Security & Privacy Agent: STRIDE, AES-256, TLS 1.3, Zero-Trust]
        Sec --> Rsk[8. Risk Analysis Agent: Likelihood x Impact = Score 1-25]
        Rsk --> SDLC[9. SDLC Selection Agent: MCDA 13-Factor Engine]
        SDLC --> Doc[10. Documentation Agent: IEEE 830 SRS, Gherkin Stories, RTM]
        Doc --> Val[11. Validation Agent: Completeness, Testability, Citation Audit]
        Val --> Appr[12. Human Approval Agent: HITL Review & Sign-off Gates]
    end

    Appr --> DB[(SQLite Immutability & Audit Ledger)]
    Appr --> UI[Interactive Governance Web Dashboard]
    Appr --> Out[Export IEEE 830 SRS Markdown & RTM Matrix]
```

### The 12 Specialized Collaborative Agents:
1. **Coordinator Agent:** Manages execution flow, task assignment, shared blackboard state, and error handling.
2. **Stakeholder Interaction Agent:** Conducts adaptive interviews with dynamic follow-up questions when inputs lack metrics or boundaries.
3. **Requirement Extraction Agent:** Transforms unstructured inputs into atomic, structured candidate requirements with source attribution.
4. **Clarification Agent:** Scans for subjective adjectives ("fast", "user-friendly", "adequate"), passive voice, and missing error conditions, injecting precise SLA targets.
5. **Classification Agent:** Performs multi-label categorization across 13 financial software engineering dimensions.
6. **Conflict-Detection Agent:** Identifies contradictions (e.g., GDPR Right to Erasure vs. FATF 5-Year Regulatory Retention, or Sub-second Latency vs. Synchronous HSM Signatures) and provides reconciliation options.
7. **Compliance Agent (RAG Grounding):** Maps requirements to authoritative regulations (PCI-DSS v4.0, GDPR, SOX 404, Basel III/IV, ISO 27001, RBI Digital Lending) with confidence scores and mandatory evidence checklists.
8. **Security & Privacy Agent:** Embeds cryptographic baselines (AES-256-GCM, TLS 1.3), zero-trust architecture, tokenization, and Maker-Checker dual control.
9. **Risk-Analysis Agent:** Computes quantitative risk scores (Likelihood 1-5 × Impact 1-5 = 1-25) and assigns mitigation controls and owner roles.
10. **SDLC Selection Agent:** Evaluates 13 financial project factors via Multi-Criteria Decision Analysis (MCDA) to recommend Waterfall, V-Model, Spiral, Agile, DevSecOps, or Hybrid models.
11. **Documentation Agent:** Synthesizes ISO/IEC/IEEE 29148 compliant Software Requirements Specifications (SRS), Gherkin User Stories, Use Cases, and the complete Requirements Traceability Matrix (RTM).
12. **Validation & Human-Approval Agent:** Computes the composite institutional quality score and manages mandatory human sign-off gates.

---

## 🛡 Regulatory Knowledge Base & Retrieval-Grounded Engine (RAG)

FinReqAI includes an authoritative financial regulatory corpus with verified citations:
- **PCI-DSS v4.0:** Req 3.4 (PAN unreadability/AES-256), Req 8.3 (MFA enforcement), Req 10.2 (Automated audit trails).
- **GDPR (EU 2016/679):** Article 25 (Privacy by Design), Article 17 (Right to Erasure & reconciliation with retention).
- **SOX 404:** Internal controls over financial reporting, Segregation of Duties (SoD), Maker-Checker approval gates.
- **Basel III/IV (BCBS 239):** Risk data aggregation, lineage tracking, and real-time capital buffer monitoring.
- **ISO/IEC 27001 (2022):** Annex A.8.24 (Cryptographic controls and 90-day automated key rotation).
- **RBI Master Directions (Digital Lending):** Direct bank-to-bank disbursals, prohibition of third-party pool accounts, mandatory Key Fact Statements (KFS).

---

## 🔄 SDLC Selection Decision Engine (MCDA)

The engine evaluates **13 project decision factors** (scored 1.0 to 5.0) using weighted multi-criteria similarity metrics:
1. Requirement Stability
2. Regulatory Criticality
3. Security Risk
4. Project Complexity
5. System Size
6. Legacy-System Dependence
7. Frequency of Expected Changes
8. Need for Continuous Delivery
9. Stakeholder Availability
10. Documentation Rigor
11. Need for Formal Verification
12. Consequence of System Failure
13. Budget & Schedule Flexibility

### Supported Models & Ranked Compatibility:
- **Agile-DevSecOps Hybrid (Regulated FinTech):** Optimal for high-velocity modern financial apps needing continuous automated security (SAST/DAST/SBOM) and strict compliance audit gates.
- **DevSecOps:** Continuous CI/CD with automated security gates.
- **V-Model:** Rigorous bilateral verification and validation for high-consequence failure systems.
- **Spiral Model:** Iterative risk-driven prototyping for high technical uncertainty.
- **Agile (Scrum / Kanban):** Rapid feature velocity with adaptive customer feedback.
- **Waterfall:** Strictly linear progression for fixed-scope, fully static regulatory filings.

---

## 💼 Pre-Packaged Financial Case Studies

The platform comes pre-loaded with representative financial case studies:
1. **OmniCredit — Digital Loan Origination & Credit Assessment:** Automated retail/commercial lending with real-time bureau scoring, KFS generation, and direct bank disbursal.
2. **SentinelShield — Real-Time Transaction Fraud Detection & AML:** High-throughput streaming fraud engine evaluating 15,000 TPS with sub-50ms latency, OFAC screening, and SAR report generation.
3. **TrustID — Digital Banking Onboarding & Video KYC:** Mobile-first customer onboarding with document OCR, 3D facial liveness biometric verification, and GDPR-compliant consent management.

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8 or higher (macOS, Linux, or Windows)
- **Zero external pip packages required!** The core system runs entirely on the Python Standard Library.

### 1. Run Automated Verification Tests
```bash
python3 main.py --test
```
*Executes all 8 unit and integration tests covering security masking, agent extraction, conflict detection, regulatory grounding, and MCDA SDLC recommendation.*

### 2. Run CLI Case Study Pipeline
```bash
python3 main.py --case loan_origination
```
*Other available case studies:* `--case fraud_detection` or `--case customer_onboarding`.

### 3. Launch the Interactive Governance Web Dashboard
```bash
python3 server.py 8000
```
Open **[http://localhost:8000](http://localhost:8000)** in your web browser.

Alternatively, use the launcher script:
```bash
./run.sh 8000
```

---

## 🖥 Web Dashboard Features

- **Agent Fleet Monitor:** Visual cards showing all 12 agents, their status, and real-time execution log terminal.
- **Requirements Explorer:** Filter requirements by category, risk level, or keyword; view detailed Gherkin acceptance criteria and regulatory citations.
- **Quality & Conflict Resolver:** Review detected contradictions (e.g. Erasure vs. Retention) with architectural resolution trade-offs.
- **Regulatory Grounding (RAG):** Inspect matched regulatory clauses, confidence scores, and mandatory evidence required for audits.
- **SDLC Decision & Workflow Roadmap:** View compatibility percentages for all SDLC models and explore the generated 5-phase project workflow with Human Approval Gates.
- **Human-in-the-Loop Governance Queue:** Authorize, reject, or request revisions for critical baselines with digital sign-off comments.
- **Export Center:** Download formal **IEEE 830 SRS (Markdown)** or the **Requirements Traceability Matrix (JSON)** in one click.
- **Custom Project Creator:** Interactive modal to create and execute new financial projects with custom stakeholders and documents.

---

## 📂 Project Directory Structure

```
S E PROJECT/
├── README.md                      # Comprehensive project guide and architecture documentation
├── requirements.txt               # Dependency specification (Zero-dependency core)
├── run.sh                         # Quick startup shell script
├── server.py                      # Standalone HTTP REST API & Web Dashboard server
├── main.py                        # CLI entrypoint and demonstration runner
├── finreqai.db                    # Persistent SQLite database (auto-created on first run)
├── core/
│   ├── __init__.py
│   ├── models.py                  # Dataclasses (Requirement, Stakeholder, SDLC, Risk, etc.)
│   ├── database.py                # SQLite persistence, queries, and audit logging
│   ├── security.py                # PII masking (PAN, SSN, Acct) and prompt injection defense
│   └── knowledge_base.py          # Grounded regulatory corpus & RAG engine
├── agents/
│   ├── __init__.py
│   ├── base_agent.py              # Base agent class with event logging
│   ├── coordinator_agent.py       # Workflow orchestrator & multi-agent dispatcher
│   ├── stakeholder_agent.py       # Adaptive elicitation & follow-up questioning
│   ├── extraction_agent.py        # Entity & requirement extractor
│   ├── clarification_agent.py     # Ambiguity & testability inspector
│   ├── classification_agent.py    # 13-dimensional multi-label classifier
│   ├── conflict_agent.py          # Contradiction & trade-off detector
│   ├── compliance_agent.py        # Regulatory grounding & citation linker
│   ├── security_agent.py          # STRIDE, AES-256, TLS 1.3, Zero-Trust controls
│   ├── risk_agent.py              # Quantitative risk assessor (Likelihood x Impact)
│   ├── sdlc_agent.py              # SDLC selection & workflow roadmap synthesizer
│   ├── documentation_agent.py     # IEEE 830 SRS, Gherkin stories & RTM generator
│   ├── validation_agent.py        # Quality index & completeness verification
│   └── approval_agent.py          # Human-in-the-loop review queue manager
├── engine/
│   ├── __init__.py
│   ├── orchestrator.py            # High-level pipeline execution controller
│   └── sdlc_recommender.py        # Algorithmic MCDA SDLC scoring matrix
├── data/
│   ├── case_studies.py            # Authoritative financial case studies
│   └── regulations.json           # Regulatory clauses and evidence checklists
├── web/
│   ├── index.html                 # Executive single-page governance web application
│   ├── css/
│   │   └── styles.css             # FinTech dark theme styling
│   └── js/
│       └── app.js                 # Frontend interactive logic and API integration
└── tests/
    ├── __init__.py
    ├── test_agents.py             # Multi-agent capabilities unit tests
    ├── test_sdlc_engine.py        # SDLC recommender & MCDA scoring tests
    ├── test_security.py           # PII masking & prompt injection tests
    └── test_end_to_end.py         # Full pipeline end-to-end integration test
```

---

## 📄 License & Attribution
Developed for Software Engineering Research and Financial Technology Compliance. Complies with IEEE 830, ISO/IEC/IEEE 29148, PCI-DSS v4.0, GDPR, SOX 404, and Basel Committee on Banking Supervision standards.
# Se-project
