#!/usr/bin/env python3
"""
FinReqAI — Agentic Requirements Engineering & SDLC Governance Platform.
Command-Line Interface (CLI) & Demonstration Entrypoint.
"""

import argparse
import sys
import os
import unittest

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from engine.orchestrator import PipelineOrchestrator
from server import run_server


def print_banner():
    banner = r"""
================================================================================
   ______ _       ____                  ___     ____ 
  / ____/(_)____ / __ \ ___   ____ _   /   |   /  _/ 
 / /_   / // __ \/ /_/ // _ \ / __ `/  / /| |   / /   
/ __/  / // / / / _, _//  __// /_/ /  / ___ | _/ /    
/_/    /_//_/ /_/_/ |_| \___/ \__, /  /_/  |_|/___/    
                             /____/                   
 Agentic Requirements Engineering & SDLC Governance for Financial Systems
================================================================================
"""
    print(banner)


def run_cli_case_study(case_key="loan_origination"):
    print_banner()
    print(f"[*] Executing Multi-Agent Requirements Pipeline for Case Study: '{case_key}'...\n")

    orchestrator = PipelineOrchestrator()
    state = orchestrator.run_case_study(case_key)

    reqs = state.get("requirements", [])
    workflow = state.get("sdlc_workflow")
    rankings = state.get("sdlc_rankings", [])
    scorecard = state.get("quality_scorecard", {})
    conflicts = state.get("conflict_issues", [])
    ambiguities = state.get("ambiguity_issues", [])

    print(f"✔ Pipeline successfully completed across 12 autonomous collaborative agents!")
    print(f"--------------------------------------------------------------------------------")
    print(f"Project:     {state.get('project_name')}")
    print(f"Domain:      {state.get('project_domain')}")
    print(f"Quality Idx: {scorecard.get('composite_quality_score')}% ({scorecard.get('verdict')})")
    print(f"Total Reqs:  {len(reqs)} Extracted & Formally Classified")
    print(f"Ambiguities: {len(ambiguities)} Refined & Clarified")
    print(f"Conflicts:   {len(conflicts)} Detected & Trade-offs Analyzed")
    print(f"--------------------------------------------------------------------------------\n")

    print(f"--- [Top SDLC Recommendation] ---")
    if rankings:
        top = rankings[0]
        print(f"Recommended Model: {top['model_name']} (Score: {top['score']}%)")
        print(f"Justification:     {top['rationale']}\n")

    print(f"--- [SDLC Phases & Governance Gates] ---")
    if workflow:
        for phase in workflow.phases:
            print(f"  • {phase.phase_name}")
            print(f"    Roles: {', '.join(phase.responsible_roles)}")
            print(f"    Gate:  {phase.human_approval_gate}")

    print(f"\n--- [Sample Extracted Requirements with Grounded Citations] ---")
    for r in reqs[:4]:
        print(f"  [{r.id}] ({r.priority} | Risk: {r.risk_level} | Conf: {int(r.confidence_score*100)}%)")
        print(f"    Statement: {r.statement}")
        print(f"    Citations: {', '.join(r.citations) if r.citations else 'Institutional Baseline'}")
        if r.acceptance_criteria:
            print(f"    Gherkin Criteria: {r.acceptance_criteria[0]}")
        print()

    print(f"--------------------------------------------------------------------------------")
    print(f"Full IEEE 830 SRS, RTM matrix, and SQLite database saved to finreqai.db")
    print(f"To launch the interactive Web Dashboard, run: python3 server.py")
    print(f"================================================================================\n")


def run_tests():
    print("[*] Running FinReqAI Verification Test Suite...")
    loader = unittest.TestLoader()
    suite = loader.discover(os.path.join(PROJECT_ROOT, "tests"))
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)


def main():
    parser = argparse.ArgumentParser(description="FinReqAI — Agentic Requirements Engineering & SDLC Governance Platform")
    parser.add_argument("--case", type=str, default="loan_origination", choices=["loan_origination", "fraud_detection", "customer_onboarding"], help="Financial case study to run")
    parser.add_argument("--test", action="store_true", help="Run automated test suite")
    parser.add_argument("--serve", action="store_true", help="Start the interactive web server")
    parser.add_argument("--port", type=int, default=8000, help="Port for web server (default: 8000)")

    args = parser.parse_args()

    if args.test:
        run_tests()
    elif args.serve:
        print_banner()
        run_server(args.port)
    else:
        run_cli_case_study(args.case)


if __name__ == "__main__":
    main()
