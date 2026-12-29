# src/swarmforge/consensus_score.py

from typing import Dict, List

from .consensus_proposal import ConsensusProposal

def calculate_score(proposals: List[ConsensusProposal], peer_scores: Dict[str, float]) -> Dict[str, float]:
    """
    Calculate the score of each proposal based on the scores from its peers.

    Args:
        proposals (List[ConsensusProposal]): A list of consensus proposals.
        peer_scores (Dict[str, float]): A dictionary of peer IDs and their scores.

    Returns:
        Dict[str, float]: A dictionary of proposal IDs and their scores.
    """
    proposal_scores = {proposal.id: 0.0 for proposal in proposals}

    for proposal in proposals:
        for voter in proposal.voters:
            if voter in peer_scores:
                proposal_scores[proposal.id] += peer_scores[voter]

    return proposal_scores
