"""
SQLite Database Layer for FinReqAI with full persistence, audit logging, and transactional integrity.
"""

import sqlite3
import json
import os
import time
from typing import List, Dict, Any, Optional
from core.models import (
    Requirement, Stakeholder, AmbiguityIssue, ConflictIssue,
    ComplianceMapping, RiskItem, SDLCWorkflow, ApprovalRequest, AuditLogEntry
)

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "finreqai.db")


class Database:
    def __init__(self, db_file: str = DB_PATH):
        self.db_file = db_file
        self._init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_file)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()

            # Projects table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                domain TEXT NOT NULL,
                description TEXT,
                created_at REAL,
                status TEXT
            );
            """)

            # Requirements table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS requirements (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                statement TEXT NOT NULL,
                categories TEXT,
                source_stakeholder TEXT,
                stakeholder_role TEXT,
                business_justification TEXT,
                priority TEXT,
                dependencies TEXT,
                assumptions TEXT,
                acceptance_criteria TEXT,
                applicable_regulations TEXT,
                risk_level TEXT,
                confidence_score REAL,
                approval_status TEXT,
                citations TEXT,
                raw_source_snippet TEXT,
                created_at REAL,
                updated_at REAL
            );
            """)

            # Stakeholders table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS stakeholders (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                department TEXT,
                concerns TEXT,
                raw_inputs TEXT,
                adaptive_answers TEXT
            );
            """)

            # Ambiguity Issues table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS ambiguity_issues (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                requirement_id TEXT,
                text_snippet TEXT,
                issue_type TEXT,
                reason TEXT,
                suggested_clarification TEXT,
                status TEXT
            );
            """)

            # Conflict Issues table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS conflict_issues (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                requirement_id_1 TEXT,
                requirement_id_2 TEXT,
                conflict_type TEXT,
                description TEXT,
                severity TEXT,
                resolution_options TEXT,
                status TEXT
            );
            """)

            # Compliance Mappings table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS compliance_mappings (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                requirement_id TEXT,
                regulation TEXT,
                clause TEXT,
                control_name TEXT,
                description TEXT,
                evidence_required TEXT,
                confidence_score REAL,
                is_mandatory INTEGER
            );
            """)

            # Risk Items table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS risk_items (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                requirement_id TEXT,
                title TEXT,
                category TEXT,
                likelihood INTEGER,
                impact INTEGER,
                risk_score INTEGER,
                mitigation_strategy TEXT,
                owner_role TEXT
            );
            """)

            # SDLC Workflows table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS sdlc_workflows (
                project_id TEXT PRIMARY KEY,
                model_name TEXT,
                rationale TEXT,
                overall_suitability_score REAL,
                workflow_json TEXT
            );
            """)

            # Approvals table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS approvals (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                item_type TEXT,
                item_id TEXT,
                title TEXT,
                summary TEXT,
                required_approver_role TEXT,
                status TEXT,
                comments TEXT,
                approved_by TEXT,
                timestamp REAL
            );
            """)

            # Audit Log table
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id TEXT PRIMARY KEY,
                project_id TEXT,
                timestamp REAL,
                agent_name TEXT,
                action TEXT,
                details TEXT,
                target_id TEXT
            );
            """)

            conn.commit()

    def save_project(self, project_id: str, name: str, domain: str, description: str, status: str = "IN_PROGRESS"):
        with self.get_connection() as conn:
            conn.execute("""
            INSERT OR REPLACE INTO projects (id, name, domain, description, created_at, status)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (project_id, name, domain, description, time.time(), status))
            conn.commit()

    def log_audit(self, project_id: str, agent_name: str, action: str, details: str, target_id: Optional[str] = None):
        import uuid
        with self.get_connection() as conn:
            conn.execute("""
            INSERT INTO audit_logs (id, project_id, timestamp, agent_name, action, details, target_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (str(uuid.uuid4())[:8], project_id, time.time(), agent_name, action, details, target_id))
            conn.commit()

    def get_audit_logs(self, project_id: str) -> List[Dict[str, Any]]:
        with self.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM audit_logs WHERE project_id = ? ORDER BY timestamp ASC", (project_id,))
            return [dict(row) for row in cursor.fetchall()]

    def save_requirements(self, project_id: str, requirements: List[Requirement]):
        with self.get_connection() as conn:
            for r in requirements:
                conn.execute("""
                INSERT OR REPLACE INTO requirements (
                    id, project_id, statement, categories, source_stakeholder,
                    stakeholder_role, business_justification, priority, dependencies,
                    assumptions, acceptance_criteria, applicable_regulations, risk_level,
                    confidence_score, approval_status, citations, raw_source_snippet,
                    created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    r.id, project_id, r.statement, json.dumps(r.categories), r.source_stakeholder,
                    r.stakeholder_role, r.business_justification, r.priority, json.dumps(r.dependencies),
                    json.dumps(r.assumptions), json.dumps(r.acceptance_criteria),
                    json.dumps(r.applicable_regulations), r.risk_level, r.confidence_score,
                    r.approval_status, json.dumps(r.citations), r.raw_source_snippet,
                    r.created_at, r.updated_at
                ))
            conn.commit()

    def get_requirements(self, project_id: str) -> List[Dict[str, Any]]:
        with self.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM requirements WHERE project_id = ? ORDER BY id ASC", (project_id,))
            rows = cursor.fetchall()
            result = []
            for row in rows:
                d = dict(row)
                d["categories"] = json.loads(d["categories"] or "[]")
                d["dependencies"] = json.loads(d["dependencies"] or "[]")
                d["assumptions"] = json.loads(d["assumptions"] or "[]")
                d["acceptance_criteria"] = json.loads(d["acceptance_criteria"] or "[]")
                d["applicable_regulations"] = json.loads(d["applicable_regulations"] or "[]")
                d["citations"] = json.loads(d["citations"] or "[]")
                result.append(d)
            return result

    def update_requirement_status(self, req_id: str, status: str, comments: str = ""):
        with self.get_connection() as conn:
            conn.execute("UPDATE requirements SET approval_status = ?, updated_at = ? WHERE id = ?", (status, time.time(), req_id))
            conn.commit()

    def save_ambiguities(self, project_id: str, items: List[AmbiguityIssue]):
        with self.get_connection() as conn:
            for item in items:
                conn.execute("""
                INSERT OR REPLACE INTO ambiguity_issues (id, project_id, requirement_id, text_snippet, issue_type, reason, suggested_clarification, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (item.id, project_id, item.requirement_id, item.text_snippet, item.issue_type, item.reason, item.suggested_clarification, item.status))
            conn.commit()

    def save_conflicts(self, project_id: str, items: List[ConflictIssue]):
        with self.get_connection() as conn:
            for item in items:
                conn.execute("""
                INSERT OR REPLACE INTO conflict_issues (id, project_id, requirement_id_1, requirement_id_2, conflict_type, description, severity, resolution_options, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (item.id, project_id, item.requirement_id_1, item.requirement_id_2, item.conflict_type, item.description, item.severity, json.dumps(item.resolution_options), item.status))
            conn.commit()

    def save_compliance_mappings(self, project_id: str, items: List[ComplianceMapping]):
        with self.get_connection() as conn:
            for item in items:
                conn.execute("""
                INSERT OR REPLACE INTO compliance_mappings (id, project_id, requirement_id, regulation, clause, control_name, description, evidence_required, confidence_score, is_mandatory)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (item.id, project_id, item.requirement_id, item.regulation, item.clause, item.control_name, item.description, item.evidence_required, item.confidence_score, 1 if item.is_mandatory else 0))
            conn.commit()

    def save_risks(self, project_id: str, items: List[RiskItem]):
        with self.get_connection() as conn:
            for item in items:
                conn.execute("""
                INSERT OR REPLACE INTO risk_items (id, project_id, requirement_id, title, category, likelihood, impact, risk_score, mitigation_strategy, owner_role)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (item.id, project_id, item.requirement_id, item.title, item.category, item.likelihood, item.impact, item.risk_score, item.mitigation_strategy, item.owner_role))
            conn.commit()

    def save_sdlc_workflow(self, project_id: str, workflow: SDLCWorkflow):
        with self.get_connection() as conn:
            conn.execute("""
            INSERT OR REPLACE INTO sdlc_workflows (project_id, model_name, rationale, overall_suitability_score, workflow_json)
            VALUES (?, ?, ?, ?, ?)
            """, (project_id, workflow.model_name, workflow.rationale, workflow.overall_suitability_score, json.dumps(workflow.to_dict())))
            conn.commit()

    def save_approval_request(self, project_id: str, req: ApprovalRequest):
        with self.get_connection() as conn:
            conn.execute("""
            INSERT OR REPLACE INTO approvals (id, project_id, item_type, item_id, title, summary, required_approver_role, status, comments, approved_by, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (req.id, project_id, req.item_type, req.item_id, req.title, req.summary, req.required_approver_role, req.status, req.comments, req.approved_by, req.timestamp))
            conn.commit()

    def resolve_approval(self, approval_id: str, status: str, approved_by: str, comments: str = ""):
        with self.get_connection() as conn:
            conn.execute("""
            UPDATE approvals SET status = ?, approved_by = ?, comments = ? WHERE id = ?
            """, (status, approved_by, comments, approval_id))
            conn.commit()
