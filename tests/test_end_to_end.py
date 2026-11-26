"""
End-to-End integration test running the complete FinReqAI pipeline on the Loan Origination case study.
"""
import unittest
import os
from engine.orchestrator import PipelineOrchestrator
from core.database import Database

TEST_DB = "/tmp/test_finreqai.db"


class TestEndToEndPipeline(unittest.TestCase):
    def setUp(self):
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)
        self.db = Database(TEST_DB)
        self.orchestrator = PipelineOrchestrator(self.db)

    def tearDown(self):
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)

    def test_run_loan_case_study(self):
        state = self.orchestrator.run_case_study("loan_origination")

        # 1. Assert Requirements generated and saved
        reqs = self.db.get_requirements("CS-LOAN-01")
        self.assertGreater(len(reqs), 5)

        # 2. Assert SDLC Workflow generated
        workflow = state.get("sdlc_workflow")
        self.assertIsNotNone(workflow)
        self.assertGreater(len(workflow.phases), 0)

        # 3. Assert Quality Scorecard
        scorecard = state.get("quality_scorecard")
        self.assertIsNotNone(scorecard)
        self.assertGreater(scorecard["composite_quality_score"], 70.0)

        # 4. Assert Traceability Matrix (RTM) generated
        rtm = state.get("rtm_entries")
        self.assertGreater(len(rtm), 0)

        # 5. Assert IEEE 830 SRS document generated
        srs = state.get("srs_document")
        self.assertIn("SOFTWARE REQUIREMENTS SPECIFICATION", srs)
        self.assertIn("IEEE 830", srs)

        # 6. Assert Human Approval queue created
        approvals = state.get("approval_queue")
        self.assertGreater(len(approvals), 0)

        # 7. Test resolving approval
        apv_id = approvals[0].id
        resolved = self.orchestrator.resolve_human_approval("CS-LOAN-01", apv_id, "APPROVE", "Elena Rostova (Compliance Officer)", "Reviewed and compliant with RBI & SOX.")
        self.assertTrue(resolved)

        # 8. Assert Audit Trail logs
        logs = self.db.get_audit_logs("CS-LOAN-01")
        self.assertGreater(len(logs), 5)


if __name__ == "__main__":
    unittest.main()
