from typing import Dict, List, Optional
from dataclasses import dataclass

@dataclass
class ConsensusProposal:
    """
    A self-contained data structure for consensus proposals.
    """
    proposal_id: str
    proposed_value: str
    proposed_by: str
    supporters: List[str]
    votes_for: int = 0
    votes_against: int = 0
    is_resolved: Optional[bool] = None

    def add_supporter(self, agent: str) -> None:
        """Add an agent as a supporter to the proposal."""
        if agent not in self.supporters:
            self.supporters.append(agent)

    def vote(self, agent: str, vote: str) -> None:
        """Record agent's vote for or against the proposal."""
        if vote not in ('for', 'against'):
            raise ValueError(f"Invalid vote: {vote}")
        if vote == 'for':
            self.votes_for += 1
        else:
            self.votes_against += 1

        # Resolve the proposal if all agents have voted
        if self.votes_for + self.votes_against == len(self.supporters):
            self.is_resolved = self.votes_for > self.votes_against

    def __repr__(self) -> str:
        return (
            f"Proposal({self.proposal_id}, {self.proposed_value}, "
            f"{self.proposed_by}, {self.supporters}, {self.votes_for}, "
            f"{self.votes_against}, {self.is_resolved})"
        )
