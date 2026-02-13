from dataclasses import dataclass
import json
from pathlib import Path


@dataclass
class PolicyDecision:
    allowed: bool
    needs_approval: bool
    risk_level: str
    reason: str


class ActionPolicy:
    """
    Lightweight policy engine for autonomous actions.
    High-risk actions are denied or require explicit approval.
    """

    SAFE_ACTIONS = {
        "research",
        "summarize",
        "diagnose",
        "report",
        "analyze_market",
        "read_file",
        "list_directory",
    }
    APPROVAL_ACTIONS = {
        "execute_shell",
        "install_dependency",
        "modify_files",
        "web_post",
        "send_email",
        "financial_trade",
    }
    DENIED_ACTIONS = {
        "delete_system_files",
        "exfiltrate_data",
        "credential_dump",
    }

    def __init__(self, policy_path: str = None):
        self._safe_actions = set(self.SAFE_ACTIONS)
        self._approval_actions = set(self.APPROVAL_ACTIONS)
        self._denied_actions = set(self.DENIED_ACTIONS)
        self._load_owner_policy(policy_path)

    def _load_owner_policy(self, policy_path: str = None):
        candidates = []
        if policy_path:
            candidates.append(Path(policy_path))
        candidates.append(Path.cwd() / "config" / "policy_rules.json")

        for candidate in candidates:
            if not candidate.exists():
                continue
            try:
                payload = json.loads(candidate.read_text())
                self._safe_actions.update({x.strip().lower() for x in payload.get("safe_actions", [])})
                self._approval_actions.update(
                    {x.strip().lower() for x in payload.get("approval_actions", [])}
                )
                # Owner may add extra denied actions, but cannot remove immutable deny actions.
                self._denied_actions.update({x.strip().lower() for x in payload.get("denied_actions", [])})
                return
            except Exception:
                return

    def evaluate(self, action: str, approved: bool = False) -> PolicyDecision:
        normalized = action.strip().lower()

        if normalized in self._denied_actions:
            return PolicyDecision(
                allowed=False,
                needs_approval=False,
                risk_level="critical",
                reason="Action denied by policy.",
            )

        if normalized in self._approval_actions:
            if approved:
                return PolicyDecision(
                    allowed=True,
                    needs_approval=False,
                    risk_level="high",
                    reason="Action approved by King.",
                )
            return PolicyDecision(
                allowed=False,
                needs_approval=True,
                risk_level="high",
                reason="Action requires explicit King approval.",
            )

        if normalized in self._safe_actions:
            return PolicyDecision(
                allowed=True,
                needs_approval=False,
                risk_level="low",
                reason="Action is permitted.",
            )

        return PolicyDecision(
            allowed=False,
            needs_approval=True,
            risk_level="medium",
            reason="Unknown action category requires approval.",
        )
