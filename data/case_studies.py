"""
Authoritative Financial Sector Case Studies for FinReqAI Evaluation and Demonstration.
Includes Digital Banking Onboarding, Core Loan Origination, Real-Time Fraud Detection,
and Cross-Border Payments.
"""

from typing import Dict, Any, List
from core.models import Stakeholder


CASE_STUDIES: Dict[str, Dict[str, Any]] = {
    "loan_origination": {
        "id": "CS-LOAN-01",
        "name": "OmniCredit — Digital Loan Origination & Automated Credit Assessment",
        "domain": "Loan Origination & Credit Assessment",
        "domain_code": "LOAN",
        "description": "An automated end-to-end commercial and retail loan origination platform with real-time bureau scoring, financial ledger analysis, collateral valuation, and direct disbursal.",
        "stakeholders": [
            Stakeholder(
                id="SH-01",
                name="Sarah Jenkins",
                role="Head of Retail Lending & Product Owner",
                department="Retail Banking Operations",
                raw_inputs=[
                    "Retail customers must be able to apply for personal loans up to $50,000 on mobile devices and receive instant algorithmic pre-approval.",
                    "The system must check external credit bureaus (Equifax, Experian) and calculate debt-to-income ratio in real time.",
                    "Loan disbursements must be completed directly to the borrower verified bank account within 10 minutes of agreement signing."
                ]
            ),
            Stakeholder(
                id="SH-02",
                name="David Chen",
                role="Chief Information Security Officer (CISO)",
                department="Information Security & Cyber Defense",
                raw_inputs=[
                    "All applicant tax documents, pay stubs, and banking statements must be encrypted with AES-256 at rest and TLS 1.3 in transit.",
                    "No credit card numbers or raw bank credentials should ever be logged in plain text anywhere in the infrastructure.",
                    "System administrators must authenticate using hardware token FIDO2 MFA to access loan records."
                ]
            ),
            Stakeholder(
                id="SH-03",
                name="Elena Rostova",
                role="Chief Compliance & Legal Officer",
                department="Regulatory Affairs",
                raw_inputs=[
                    "Under RBI Digital Lending and SOX 404 guidelines, loan disbursals must execute directly between the bank and borrower with zero third-party pool accounts.",
                    "A mandatory Key Fact Statement (KFS) displaying the all-inclusive APR must be presented and acknowledged by the borrower before loan execution.",
                    "Applicants have the right to request erasure of marketing data, but all credit risk assessment audit logs must be retained for at least 5 years."
                ]
            ),
            Stakeholder(
                id="SH-04",
                name="Marcus Vance",
                role="Lead Core Banking Architect",
                department="Enterprise Systems Architecture",
                raw_inputs=[
                    "The loan engine must integrate with legacy AS400 core banking via REST and MQ series message queues.",
                    "The loan decision engine must achieve sub-second response time for 95% of credit rule evaluations.",
                    "All disbursements greater than $25,000 require dual-officer Maker-Checker authorization in the underwriting portal."
                ]
            )
        ],
        "raw_documents": [
            "Internal Credit Policy Section 4.2: Maximum loan-to-value for secured loans is 80%. Automated credit scoring algorithms must reject applicants with recent default indicators. System shall maintain tamper-evident event log for model explainability.",
            "Regulatory Notice 2024-CDE: Financial entities shall enforce strict segregation of duties for all fund transfers and maintain continuous audit trails adhering to SOX 404.B."
        ]
    },

    "fraud_detection": {
        "id": "CS-FRAUD-02",
        "name": "SentinelShield — Real-Time Transaction Fraud Detection & AML Engine",
        "domain": "Fraud Detection & AML",
        "domain_code": "FRD",
        "description": "High-throughput streaming fraud detection platform evaluating millions of card and wire transactions per second with machine learning models and sanctions screening.",
        "stakeholders": [
            Stakeholder(
                id="SH-11",
                name="Rajesh Patel",
                role="Head of Financial Crime & AML Operations",
                department="Risk Management",
                raw_inputs=[
                    "The system must screen all incoming SWIFT and ACH transactions against real-time OFAC and FATF sanctions watchlists.",
                    "Any transaction showing high velocity or foreign IP anomaly must be held in an escrow quarantine queue pending AML officer review.",
                    "The system must automatically generate and export Suspicious Activity Reports (SAR) in FinCEN XML format."
                ]
            ),
            Stakeholder(
                id="SH-12",
                name="Claire Beauchamp",
                role="VP of Payment Infrastructure",
                department="Global Payments Engineering",
                raw_inputs=[
                    "Fraud evaluation must complete within 45 milliseconds so that customer card transactions at physical Point of Sale are not delayed.",
                    "The platform must sustain a peak load of 15,000 transactions per second with 99.999% uptime availability.",
                    "System must integrate with Kafka streaming clusters and Redis in-memory feature stores."
                ]
            ),
            Stakeholder(
                id="SH-13",
                name="Julian Mercer",
                role="Cardholder Data Security Lead",
                department="PCI Compliance",
                raw_inputs=[
                    "Primary Account Numbers (PAN) must be tokenized immediately upon ingestion and never stored unencrypted per PCI-DSS Requirement 3.4.",
                    "Audit logs capturing user queries on cardholder transactions must be synchronized via NTP and written to WORM storage."
                ]
            )
        ],
        "raw_documents": [
            "FATF Recommendation 10 & 16: Wire transfers must include verified originator and beneficiary details. Immediate freeze is mandatory upon sanction match.",
            "Payment Card Industry Data Security Standard v4.0: Prohibit storage of sensitive authentication data (SAD) after authorization."
        ]
    },

    "customer_onboarding": {
        "id": "CS-KYC-03",
        "name": "TrustID — Digital Banking Onboarding & Video KYC Platform",
        "domain": "Customer Onboarding & KYC",
        "domain_code": "KYC",
        "description": "Mobile-first digital onboarding pipeline incorporating government ID OCR verification, facial biometric liveness checks, and real-time AML background screening.",
        "stakeholders": [
            Stakeholder(
                id="SH-21",
                name="Priya Sharma",
                role="Product Director — Digital Bank Experience",
                department="Digital Banking Group",
                raw_inputs=[
                    "New users must be able to complete account opening in less than 4 minutes using their mobile device.",
                    "System should automatically extract ID details from national passport or driver's license scans using OCR.",
                    "Biometric facial liveness detection must prevent spoofing using 3D depth verification."
                ]
            ),
            Stakeholder(
                id="SH-22",
                name="Alexander Novak",
                role="Data Protection Officer (DPO)",
                department="Data Privacy & Compliance",
                raw_inputs=[
                    "Explicit consent must be obtained prior to collecting biometric facial embeddings per GDPR Article 25.",
                    "Biometric templates must be pseudonymized and stored in dedicated encrypted partitions separate from personal identity data.",
                    "Users must have the option to revoke consent and request complete deletion of biometric recordings."
                ]
            ),
            Stakeholder(
                id="SH-23",
                name="Arthur Pendelton",
                role="Head of Internal Audit",
                department="Regulatory Supervision",
                raw_inputs=[
                    "All video KYC recording sessions and geographic IP metadata must be timestamped and archived for 10 years per banking regulations.",
                    "Audit log entries must record the full identity of the verifying KYC officer who gave final account activation approval."
                ]
            )
        ],
        "raw_documents": [
            "Central Bank Digital Customer Onboarding Guidelines 2023: Live audio-visual interaction with geo-tagging within national territory is mandatory for tier-1 full accounts."
        ]
    }
}
