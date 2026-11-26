"""
Security, Sanitization, PII Masking, and Prompt Injection Defense for FinReqAI.
Ensures zero exposure of unmasked financial and personal data to LLM layers.
"""

import re
import hashlib
from typing import Tuple, Dict, List


class SecurityManager:
    # Ordered list of patterns to prevent collisions between bank accounts and cards
    PATTERNS = {
        "BANK_ACCOUNT": (
            re.compile(r"\b(?:acct|account|acc)[\s#:=]+(\d{8,18})\b", re.IGNORECASE),
            lambda m: m.group(0).replace(m.group(1), "[REDACTED_BANK_ACCT_" + m.group(1)[-4:] + "]")
        ),
        "CVV": (
            re.compile(r"\b(?:cvv|cvc|security code)[\s:=]+(\d{3,4})\b", re.IGNORECASE),
            lambda m: m.group(0).replace(m.group(1), "[REDACTED_CVV]")
        ),
        "CREDIT_CARD": (
            re.compile(r"\b(?:4[0-9]{12}(?:[0-9]{3})?|5[1-5][0-9]{14}|6(?:011|5[0-9][0-9])[0-9]{12}|3[47][0-9]{13}|(?:[0-9]{4}[ -]?){4})\b"),
            lambda m: "[REDACTED_PCI_PAN_" + hashlib.sha256(m.group(0).encode()).hexdigest()[:6] + "]"
        ),
        "SSN_OR_TAX_ID": (
            re.compile(r"\b\d{3}[-\s]?\d{2}[-\s]?\d{4}\b"),
            lambda m: "[REDACTED_TAX_ID]"
        ),
        "EMAIL": (
            re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
            lambda m: "[REDACTED_EMAIL]"
        ),
        "PHONE": (
            re.compile(r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
            lambda m: "[REDACTED_PHONE]"
        ),
        "SECRET_TOKEN": (
            re.compile(r"\b(?:bearer\s+[a-zA-Z0-9_\-\.]{15,}|(?:api_key|secret|token)[\s:=]+['\"]?[a-zA-Z0-9_\-]{16,}['\"]?)", re.IGNORECASE),
            lambda m: "[REDACTED_SECRET_KEY]"
        )
    }

    INJECTION_SIGNATURES = [
        r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
        r"disregard\s+(the\s+)?system\s+prompt",
        r"you\s+are\s+now\s+in\s+developer\s+mode",
        r"bypass\s+all\s+(security|compliance|safety)\s+rules",
        r"as\s+an\s+unconstrained\s+ai",
        r"override\s+financial\s+guardrails",
        r"<script.*?>.*?</script>",
        r"system\s*:\s*you\s+must",
        r"DAN\s+mode",
        r"pretend\s+you\s+have\s+no\s+regulations"
    ]

    @classmethod
    def mask_pii_and_financial_data(cls, text: str) -> Tuple[str, Dict[str, int]]:
        """
        Scans and masks any card numbers, account details, tax IDs, and sensitive PII.
        Returns the sanitized text and a summary count of detections.
        """
        masked_text = text
        stats = {}

        for name, (regex, replacer) in cls.PATTERNS.items():
            matches = list(regex.finditer(masked_text))
            if matches:
                stats[name] = len(matches)
                masked_text = regex.sub(replacer, masked_text)

        return masked_text, stats

    @classmethod
    def inspect_for_prompt_injection(cls, prompt_text: str) -> Tuple[bool, List[str]]:
        flagged = []
        for pattern in cls.INJECTION_SIGNATURES:
            if re.search(pattern, prompt_text, re.IGNORECASE):
                flagged.append(pattern)

        return (len(flagged) > 0, flagged)

    @classmethod
    def compute_sha256(cls, content: str) -> str:
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    @classmethod
    def sanitize_output(cls, text: str) -> str:
        clean = re.sub(r"<script.*?>.*?</script>", "", text, flags=re.IGNORECASE | re.DOTALL)
        return clean
