"""
Security & Privacy Engineering Agent.
Applies threat modeling (STRIDE), cryptographic baselines (AES-256, TLS 1.3),
zero-trust architecture rules, and privacy-enhancing technologies (PETs).
"""

from typing import Dict, Any, List
from agents.base_agent import BaseAgent
from core.models import Requirement, RequirementPriority


class SecurityPrivacyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SecurityPrivacyAgent",
            role="Cybersecurity & Privacy Architecture Specialist",
            description="Enforces STRIDE threat modeling, cryptographic baselines, tokenization, and zero-trust controls."
        )

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        requirements: List[Requirement] = state.get("requirements", [])
        injected_controls = []

        for req in requirements:
            text = (req.statement + " " + " ".join(req.categories)).lower()

            # Rule: Data in Transit must use TLS 1.3
            if any(w in text for w in ["api", "transmit", "network", "transfer", "endpoint", "cloud", "rest", "grpc"]):
                if not any(w in text for w in ["tls", "https", "ssl"]):
                    req.acceptance_criteria.append("GIVEN external API communication, WHEN payload is transmitted, THEN it must be encrypted with TLS 1.3 with PFS (Perfect Forward Secrecy).")

            # Rule: Data at Rest must use AES-256 or Tokenization
            if any(w in text for w in ["store", "database", "disk", "persisted", "archive", "cardholder", "pan", "account"]):
                if not any(w in text for w in ["aes-256", "tokenized", "encrypted at rest"]):
                    req.acceptance_criteria.append("GIVEN stored customer or transaction data, WHEN persisted to disk, THEN column-level AES-256-GCM encryption with HSM-managed keys must be applied.")

            # Rule: Authentication & MFA
            if any(w in text for w in ["login", "authenticate", "portal", "admin", "access", "disburse", "transfer"]):
                if "mfa" not in text and "multi-factor" not in text and "biometric" not in text:
                    req.acceptance_criteria.append("GIVEN user authentication attempt, WHEN accessing critical services, THEN FIDO2/WebAuthn or TOTP Multi-Factor Authentication must be enforced.")

            # Rule: Segregation of Duties (Maker-Checker)
            if any(w in text for w in ["disburse", "approve loan", "limit change", "wire transfer", "refund"]):
                req.acceptance_criteria.append("GIVEN financial transaction execution, WHEN initiated by an operator, THEN a secondary independent supervisor must approve prior to execution (Dual Control / Maker-Checker).")

        self.log_event("SECURITY_CONTROLS_APPLIED", f"Injected security & privacy acceptance criteria across {len(requirements)} requirements.")
        return state
