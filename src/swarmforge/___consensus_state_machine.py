# src/swarmforge/consensus_state_machine.py

from enum import Enum
from typing import Optional

class ConsensusState(Enum):
    PROPOSAL = "proposal"
    AGREEMENT = "agreement"
    DECISION = "decision"

class ConsensusStateMachine:
    """
    A small state machine for consensus between agents.
    """

    def __init__(self):
        self.state = ConsensusState.PROPOSAL

    def propose(self, proposal: str) -> None:
        """
        Propose a value and transition to 'AGREEMENT' state.
        """
        if self.state != ConsensusState.PROPOSAL:
            raise RuntimeError("Invalid state for proposal")
        self.state = ConsensusState.AGREEMENT

    def agree(self, agreement: str) -> None:
        """
        Agree to a proposal and transition to 'DECISION' state.
        """
        if self.state != ConsensusState.AGREEMENT:
            raise RuntimeError("Invalid state for agreement")
        self.state = ConsensusState.DECISION

    def decision(self) -> Optional[str]:
        """
        Return the decision if made, otherwise None. Reset to 'PROPOSAL' state.
        """
        if self.state != ConsensusState.DECISION:
            return None
        decision = self.state.value
        self.state = ConsensusState.PROPOSAL
        return decision
