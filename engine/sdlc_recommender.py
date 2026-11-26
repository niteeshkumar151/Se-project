"""
Multi-Criteria Decision Analysis (MCDA) & Algorithmic Recommendation Engine for Financial SDLC Selection.
Evaluates 13 project characteristics and generates ranked compatibility scores across:
Waterfall, V-Model, Spiral, Agile, DevSecOps, and Hybrid models.
"""

from typing import Dict, Any, List, Tuple
from core.models import SDLCWorkflow, SDLCPhase


class SDLCRecommender:
    # 13 Key Financial Software Engineering Decision Factors
    FACTORS = [
        "requirement_stability",          # 1.0 (Completely static) to 5.0 (Constantly changing)
        "regulatory_criticality",        # 1.0 (Low) to 5.0 (Strict audit / criminal liability)
        "security_risk",                 # 1.0 (Public data) to 5.0 (Core financial / HSM keys)
        "project_complexity",            # 1.0 (Simple CRUD) to 5.0 (Distributed multi-party ledger)
        "system_size",                   # 1.0 (Microservice) to 5.0 (Tier-1 Core Banking)
        "legacy_dependence",             # 1.0 (Greenfield) to 5.0 (Mainframe / 30-year AS400)
        "frequency_of_change",           # 1.0 (Annual) to 5.0 (Multiple daily deployments)
        "continuous_delivery_need",      # 1.0 (Not needed) to 5.0 (Continuous CI/CD mandate)
        "stakeholder_availability",      # 1.0 (Occasional reviews) to 5.0 (Daily active embedded)
        "documentation_rigor",           # 1.0 (Minimal) to 5.0 (Exhaustive regulatory audit proofs)
        "need_for_formal_verification",   # 1.0 (None) to 5.0 (Mathematical verification of ledgers)
        "consequence_of_failure",        # 1.0 (Minor glitch) to 5.0 (Systemic solvency collapse)
        "budget_schedule_flexibility"    # 1.0 (Strict fixed price/date) to 5.0 (Flexible value-driven)
    ]

    # Target profile vectors for standard SDLC models (values 1 to 5)
    MODEL_PROFILES = {
        "Waterfall": {
            "requirement_stability": 1.5,
            "regulatory_criticality": 4.5,
            "security_risk": 3.5,
            "project_complexity": 2.5,
            "system_size": 4.0,
            "legacy_dependence": 4.5,
            "frequency_of_change": 1.2,
            "continuous_delivery_need": 1.0,
            "stakeholder_availability": 1.5,
            "documentation_rigor": 5.0,
            "need_for_formal_verification": 3.5,
            "consequence_of_failure": 4.0,
            "budget_schedule_flexibility": 1.0
        },
        "V-Model (Verification & Validation)": {
            "requirement_stability": 2.0,
            "regulatory_criticality": 5.0,
            "security_risk": 4.5,
            "project_complexity": 3.8,
            "system_size": 4.2,
            "legacy_dependence": 4.0,
            "frequency_of_change": 1.8,
            "continuous_delivery_need": 2.0,
            "stakeholder_availability": 2.5,
            "documentation_rigor": 5.0,
            "need_for_formal_verification": 5.0,
            "consequence_of_failure": 5.0,
            "budget_schedule_flexibility": 1.5
        },
        "Spiral Model": {
            "requirement_stability": 3.0,
            "regulatory_criticality": 4.0,
            "security_risk": 4.5,
            "project_complexity": 5.0,
            "system_size": 4.0,
            "legacy_dependence": 3.5,
            "frequency_of_change": 3.0,
            "continuous_delivery_need": 2.5,
            "stakeholder_availability": 3.5,
            "documentation_rigor": 4.0,
            "need_for_formal_verification": 4.0,
            "consequence_of_failure": 4.8,
            "budget_schedule_flexibility": 3.0
        },
        "Agile (Scrum / Kanban)": {
            "requirement_stability": 4.8,
            "regulatory_criticality": 2.5,
            "security_risk": 2.5,
            "project_complexity": 3.0,
            "system_size": 2.5,
            "legacy_dependence": 2.0,
            "frequency_of_change": 4.8,
            "continuous_delivery_need": 4.5,
            "stakeholder_availability": 5.0,
            "documentation_rigor": 2.0,
            "need_for_formal_verification": 1.8,
            "consequence_of_failure": 2.5,
            "budget_schedule_flexibility": 4.8
        },
        "DevSecOps (Continuous Security)": {
            "requirement_stability": 4.2,
            "regulatory_criticality": 4.2,
            "security_risk": 4.8,
            "project_complexity": 4.0,
            "system_size": 3.5,
            "legacy_dependence": 2.5,
            "frequency_of_change": 5.0,
            "continuous_delivery_need": 5.0,
            "stakeholder_availability": 4.2,
            "documentation_rigor": 4.0,
            "need_for_formal_verification": 3.5,
            "consequence_of_failure": 4.5,
            "budget_schedule_flexibility": 3.8
        },
        "Agile-DevSecOps Hybrid (Regulated FinTech)": {
            "requirement_stability": 3.8,
            "regulatory_criticality": 4.8,
            "security_risk": 4.8,
            "project_complexity": 4.5,
            "system_size": 4.0,
            "legacy_dependence": 3.5,
            "frequency_of_change": 4.2,
            "continuous_delivery_need": 4.8,
            "stakeholder_availability": 4.5,
            "documentation_rigor": 4.8,
            "need_for_formal_verification": 4.2,
            "consequence_of_failure": 4.8,
            "budget_schedule_flexibility": 3.2
        }
    }

    @classmethod
    def evaluate_project(cls, project_factors: Dict[str, float]) -> List[Dict[str, Any]]:
        """
        Calculates similarity / suitability distance using weighted Euclidean & cosine metric.
        Returns ranked list of SDLC models with compatibility scores and justifications.
        """
        weights = {
            "regulatory_criticality": 1.6,
            "security_risk": 1.5,
            "consequence_of_failure": 1.4,
            "frequency_of_change": 1.3,
            "continuous_delivery_need": 1.2,
            "documentation_rigor": 1.2,
            "requirement_stability": 1.1,
            "need_for_formal_verification": 1.1,
            "project_complexity": 1.0,
            "system_size": 0.9,
            "legacy_dependence": 0.9,
            "stakeholder_availability": 0.8,
            "budget_schedule_flexibility": 0.8
        }

        rankings = []
        max_possible_dist = 0
        for f in cls.FACTORS:
            w = weights.get(f, 1.0)
            max_possible_dist += w * (4.0 ** 2)

        for model_name, profile in cls.MODEL_PROFILES.items():
            dist = 0.0
            factor_deltas = {}
            for f in cls.FACTORS:
                actual = project_factors.get(f, 3.0)
                expected = profile[f]
                w = weights.get(f, 1.0)
                diff = actual - expected
                dist += w * (diff ** 2)
                factor_deltas[f] = round(diff, 2)

            # Convert distance to normalized percentage [0% to 100%]
            score = max(10.0, round(100.0 * (1.0 - (dist / max_possible_dist)), 1))

            rationale = cls._generate_rationale(model_name, score, project_factors)
            rankings.append({
                "model_name": model_name,
                "score": score,
                "factor_deltas": factor_deltas,
                "rationale": rationale
            })

        rankings.sort(key=lambda x: x["score"], reverse=True)
        return rankings

    @staticmethod
    def _generate_rationale(model_name: str, score: float, factors: Dict[str, float]) -> str:
        reg = factors.get("regulatory_criticality", 3.0)
        sec = factors.get("security_risk", 3.0)
        chg = factors.get("frequency_of_change", 3.0)

        if "Hybrid" in model_name:
            return (
                f"Optimal match ({score}%): Balances rapid iterative customer feature delivery with mandatory "
                f"regulatory compliance gates (PCI-DSS/GDPR/Basel) and automated DevSecOps CI/CD security controls."
            )
        elif "DevSecOps" in model_name:
            return (
                f"Strong match ({score}%): Recommended because continuous delivery ({factors.get('continuous_delivery_need', 3.0)}/5) "
                f"and security risk ({sec}/5) require automated SAST/DAST pipeline enforcement at every commit."
            )
        elif "V-Model" in model_name:
            return (
                f"High-governance match ({score}%): Recommended when regulatory criticality ({reg}/5) and consequence of failure "
                f"demand dual-sided requirements-to-verification traceability and rigorous validation gates."
            )
        elif "Spiral" in model_name:
            return (
                f"Risk-driven match ({score}%): Suitable when technical uncertainty and architectural risk require multi-cycle "
                f"prototyping and extensive risk mitigations prior to committing to production phases."
            )
        elif "Agile" in model_name:
            return (
                f"Adaptive match ({score}%): Effective for rapid time-to-market and evolving requirements ({chg}/5), "
                f"but requires supplementary regulatory governance wrappers for financial audit compliance."
            )
        else:
            return (
                f"Traditional match ({score}%): Strictly linear progression; suited only if requirements are exceptionally stable "
                f"and rapid market adaptation is not required."
            )
