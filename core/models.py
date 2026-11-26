"""
Data models for the FinReqAI Multi-Agent Requirements Engineering & SDLC Governance Platform.
"""

from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any
from enum import Enum
import time
import uuid


class RequirementCategory(str, Enum):
    BUSINESS = "Business Requirement"
    FUNCTIONAL = "Functional Requirement"
    SECURITY = "Security & Cyber Defense"
    PRIVACY = "Data Privacy & Protection"
    REGULATORY = "Regulatory & Compliance"
    PERFORMANCE = "Performance & Scalability"
    AVAILABILITY = "Availability & Resilience"
    AUDITABILITY = "Auditability & Logging"
    DATA_MANAGEMENT = "Data Management & Retention"
    INTEGRATION = "Integration & APIs"
    USABILITY = "Usability & Accessibility"
    OPERATIONAL = "Operational & Maintenance"
    INFRASTRUCTURE = "Infrastructure & Cloud"


class RequirementPriority(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class ApprovalStatus(str, Enum):
    DRAFT = "DRAFT"
    PENDING_REVIEW = "PENDING_REVIEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    REVISION_REQUESTED = "REVISION_REQUESTED"


class RiskLevel(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


@dataclass
class Requirement:
    id: str
    statement: str
    categories: List[str]
    source_stakeholder: str
    stakeholder_role: str
    business_justification: str
    priority: str = RequirementPriority.HIGH.value
    dependencies: List[str] = field(default_factory=list)
    assumptions: List[str] = field(default_factory=list)
    acceptance_criteria: List[str] = field(default_factory=list)
    applicable_regulations: List[str] = field(default_factory=list)
    risk_level: str = RiskLevel.MEDIUM.value
    confidence_score: float = 0.95
    approval_status: str = ApprovalStatus.DRAFT.value
    citations: List[str] = field(default_factory=list)
    raw_source_snippet: str = ""
    created_at: float = field(default_factory=time.time)
    updated_at: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Stakeholder:
    id: str
    name: str
    role: str
    department: str
    concerns: List[str] = field(default_factory=list)
    raw_inputs: List[str] = field(default_factory=list)
    adaptive_answers: Dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class AmbiguityIssue:
    id: str
    requirement_id: str
    text_snippet: str
    issue_type: str  # e.g., "Vague Metric", "Missing Boundary", "Passive Voice", "Undefined Term"
    reason: str
    suggested_clarification: str
    status: str = "OPEN"  # OPEN, RESOLVED, DISMISSED

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ConflictIssue:
    id: str
    requirement_id_1: str
    requirement_id_2: str
    conflict_type: str  # "Contradiction", "Scope Overlap", "Resource Competition", "Policy Divergence"
    description: str
    severity: str  # HIGH, MEDIUM, LOW
    resolution_options: List[str] = field(default_factory=list)
    status: str = "OPEN"  # OPEN, RESOLVED

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ComplianceMapping:
    id: str
    requirement_id: str
    regulation: str  # e.g., "PCI-DSS v4.0", "GDPR", "SOX 404", "Basel III", "ISO 27001", "RBI Master Direction"
    clause: str  # e.g., "Req 3.4", "Article 32", "Section 404.B"
    control_name: str
    description: str
    evidence_required: str
    confidence_score: float
    is_mandatory: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class RiskItem:
    id: str
    requirement_id: str
    title: str
    category: str  # Financial, Cyber, Compliance, Operational, Reputational
    likelihood: int  # 1 (Rare) to 5 (Almost Certain)
    impact: int      # 1 (Negligible) to 5 (Catastrophic)
    risk_score: int  # likelihood * impact (1 - 25)
    mitigation_strategy: str
    owner_role: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class SDLCPhase:
    phase_name: str
    sequence: int
    activities: List[str]
    responsible_roles: List[str]
    expected_deliverables: List[str]
    security_controls: List[str]
    testing_requirements: List[str]
    compliance_checkpoints: List[str]
    entry_criteria: List[str]
    exit_criteria: List[str]
    human_approval_gate: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class SDLCWorkflow:
    model_name: str
    rationale: str
    overall_suitability_score: float
    phases: List[SDLCPhase]
    key_governance_rules: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ApprovalRequest:
    id: str
    item_type: str  # "REQUIREMENT", "SDLC_RECOMMENDATION", "COMPLIANCE_INTERPRETATION", "HIGH_RISK_OVERRIDE"
    item_id: str
    title: str
    summary: str
    required_approver_role: str
    status: str = ApprovalStatus.PENDING_REVIEW.value
    comments: str = ""
    approved_by: Optional[str] = None
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class TraceabilityEntry:
    requirement_id: str
    stakeholder_input: str
    business_goal: str
    categories: List[str]
    regulations: List[str]
    risk_id: str
    sdlc_phase: str
    verification_method: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class AuditLogEntry:
    id: str
    timestamp: float
    agent_name: str
    action: str
    details: str
    target_id: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
