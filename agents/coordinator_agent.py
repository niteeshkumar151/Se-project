"""
Central Coordinator & Orchestrator Agent.
Controls the multi-agent execution pipeline, execution order, shared blackboard state,
error recovery, and delivers real-time event telemetry.
"""

from typing import Dict, Any, List, Callable, Optional
import time
from agents.base_agent import BaseAgent
from agents.stakeholder_agent import StakeholderInteractionAgent
from agents.extraction_agent import RequirementExtractionAgent
from agents.clarification_agent import ClarificationAgent
from agents.classification_agent import ClassificationAgent
from agents.conflict_agent import ConflictDetectionAgent
from agents.compliance_agent import ComplianceAgent
from agents.security_agent import SecurityPrivacyAgent
from agents.risk_agent import RiskAnalysisAgent
from agents.sdlc_agent import SDLCSelectionAgent
from agents.documentation_agent import DocumentationAgent
from agents.validation_agent import ValidationAgent
from agents.approval_agent import HumanApprovalAgent


class CoordinatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CoordinatorAgent",
            role="Central Workflow Orchestrator & Multi-Agent Dispatcher",
            description="Controls pipeline execution sequence, manages blackboard context, and ensures governance transitions."
        )

        # Initialize the specialized agent fleet
        self.fleet: List[BaseAgent] = [
            StakeholderInteractionAgent(),
            RequirementExtractionAgent(),
            ClarificationAgent(),
            ClassificationAgent(),
            ConflictDetectionAgent(),
            ComplianceAgent(),
            SecurityPrivacyAgent(),
            RiskAnalysisAgent(),
            SDLCSelectionAgent(),
            DocumentationAgent(),
            ValidationAgent(),
            HumanApprovalAgent()
        ]

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Runs the entire multi-agent pipeline sequentially while streaming events."""
        return self.execute_pipeline(state)

    def execute_pipeline(self, state: Dict[str, Any], step_callback: Optional[Callable[[str, str], None]] = None) -> Dict[str, Any]:
        """
        Executes all 12 collaborative agents in strict dependency order,
        passing shared blackboard context and logging telemetry.
        """
        self.log_event("PIPELINE_START", f"Starting multi-agent requirements pipeline for project: {state.get('project_name', 'Default')}")
        all_events = list(self.events)

        for agent in self.fleet:
            agent_start_time = time.time()
            if step_callback:
                step_callback(agent.name, f"Executing {agent.role}...")

            # Run agent processing
            try:
                state = agent.process(state)
                duration = round(time.time() - agent_start_time, 3)
                self.log_event("AGENT_SUCCESS", f"{agent.name} executed successfully in {duration}s.")
            except Exception as e:
                self.log_event("AGENT_ERROR", f"{agent.name} encountered exception: {str(e)}")
                raise e

            # Collect events from individual agents
            all_events.extend(agent.events)

        state["pipeline_events"] = all_events
        self.log_event("PIPELINE_COMPLETE", "Multi-agent requirement gathering, analysis, and SDLC pipeline completed successfully.")
        return state
