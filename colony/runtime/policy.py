from dataclasses import dataclass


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

    def evaluate(self, action: str, approved: bool = False) -> PolicyDecision:
        normalized = action.strip().lower()

        if normalized in self.DENIED_ACTIONS:
            return PolicyDecision(
                allowed=False,
                needs_approval=False,
                risk_level="critical",
                reason="Action denied by policy.",
            )

        if normalized in self.APPROVAL_ACTIONS:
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

        if normalized in self.SAFE_ACTIONS:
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
