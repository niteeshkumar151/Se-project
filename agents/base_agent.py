"""
Base Agent Interface for the FinReqAI Multi-Agent Ecosystem.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List
import time


class BaseAgent(ABC):
    def __init__(self, name: str, role: str, description: str, confidence_threshold: float = 0.75):
        self.name = name
        self.role = role
        self.description = description
        self.confidence_threshold = confidence_threshold
        self.events: List[Dict[str, Any]] = []

    def log_event(self, action: str, details: str, target_id: str = None) -> Dict[str, Any]:
        event = {
            "timestamp": time.time(),
            "agent_name": self.name,
            "role": self.role,
            "action": action,
            "details": details,
            "target_id": target_id
        }
        self.events.append(event)
        return event

    @abstractmethod
    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes the agent's core capability on the shared blackboard state.
        Returns state updates or artifacts.
        """
        pass
