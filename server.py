"""
FinReqAI Application Server.
Provides a REST API and serves the interactive Governance Web Dashboard using Python's standard library.
Requires zero external pip packages to run!
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import urllib.parse
import os
import sys

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from engine.orchestrator import PipelineOrchestrator
from data.case_studies import CASE_STUDIES
from core.models import Stakeholder

orchestrator = PipelineOrchestrator()
current_project_state = {}


class FinReqHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.join(PROJECT_ROOT, "web"), **kwargs)

    def _send_json(self, data, status=200):
        body = json.dumps(data, default=lambda o: getattr(o, "to_dict", lambda: str(o))()).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        global current_project_state
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/case-studies":
            studies = [
                {
                    "key": k,
                    "name": v["name"],
                    "domain": v["domain"],
                    "description": v["description"],
                    "stakeholder_count": len(v["stakeholders"])
                }
                for k, v in CASE_STUDIES.items()
            ]
            self._send_json({"case_studies": studies})
            return

        elif path == "/api/project":
            if not current_project_state:
                # Default initialize with loan origination if none loaded yet
                current_project_state = orchestrator.run_case_study("loan_origination")

            self._send_json(current_project_state)
            return

        elif path == "/api/audit-logs":
            p_id = current_project_state.get("project_id", "CS-LOAN-01")
            logs = orchestrator.db.get_audit_logs(p_id)
            self._send_json({"audit_logs": logs})
            return

        elif path == "/api/export-srs":
            srs = current_project_state.get("srs_document", "# No SRS Generated")
            body = srs.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Disposition", "attachment; filename=\"Software_Requirements_Specification_IEEE830.md\"")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        elif path == "/api/export-rtm":
            rtm = current_project_state.get("rtm_entries", [])
            self._send_json({"requirements_traceability_matrix": rtm})
            return

        # Fallback to static web files
        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(length) if length > 0 else b"{}"

        try:
            payload = json.loads(post_data.decode("utf-8")) if post_data else {}
        except Exception:
            payload = {}

        global current_project_state

        if path == "/api/run-case-study":
            key = payload.get("key", "loan_origination")
            try:
                current_project_state = orchestrator.run_case_study(key)
                self._send_json({"status": "SUCCESS", "project": current_project_state})
            except Exception as e:
                self._send_json({"status": "ERROR", "message": str(e)}, status=500)
            return

        elif path == "/api/run-custom":
            try:
                name = payload.get("name", "Custom Financial System")
                domain = payload.get("domain", "Digital Banking")
                code = payload.get("domain_code", "CUST")
                desc = payload.get("description", "")
                raw_sh = payload.get("stakeholders", [])

                stakeholders = [
                    Stakeholder(
                        id=f"SH-{idx+1:02d}",
                        name=s.get("name", "Stakeholder"),
                        role=s.get("role", "Business Analyst"),
                        department=s.get("department", "Operations"),
                        raw_inputs=s.get("raw_inputs", [])
                    )
                    for idx, s in enumerate(raw_sh)
                ]

                raw_docs = payload.get("raw_documents", [])
                current_project_state = orchestrator.run_custom_project(
                    project_name=name,
                    domain=domain,
                    domain_code=code,
                    description=desc,
                    stakeholders=stakeholders,
                    raw_documents=raw_docs
                )
                self._send_json({"status": "SUCCESS", "project": current_project_state})
            except Exception as e:
                self._send_json({"status": "ERROR", "message": str(e)}, status=500)
            return

        elif path == "/api/resolve-approval":
            apv_id = payload.get("approval_id")
            action = payload.get("action", "APPROVE")
            approver = payload.get("approver", "Human Reviewer")
            comments = payload.get("comments", "")
            p_id = current_project_state.get("project_id", "CS-LOAN-01")

            orchestrator.resolve_human_approval(p_id, apv_id, action, approver, comments)

            # Update in-memory state
            for apv in current_project_state.get("approval_queue", []):
                if apv.id == apv_id:
                    apv.status = "APPROVED" if action.upper() == "APPROVE" else "REJECTED"
                    apv.approved_by = approver
                    apv.comments = comments

            self._send_json({"status": "SUCCESS", "approval_id": apv_id, "new_status": action})
            return

        self._send_json({"error": "Endpoint not found"}, status=404)


def run_server(port=8000):
    server_address = ("", port)
    httpd = HTTPServer(server_address, FinReqHandler)
    print(f"=================================================================")
    print(f"  FinReqAI Agentic Governance Platform Running on port {port}")
    print(f"  Web Dashboard: http://localhost:{port}")
    print(f"=================================================================")
    httpd.serve_forever()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    run_server(port)
