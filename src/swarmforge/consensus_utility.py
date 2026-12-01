# src/swarmforge/consensus_utility.py

"""A simple helper function to calculate consensus between agents."""

from typing import List, Tuple

def calculate_consensus(votes: List[bool]) -> Tuple[float, bool]:
    """Calculate consensus percentage and decision between True/False votes.

    Args:
        votes (List[bool]): List of boolean votes from agents.

    Returns:
        Tuple[float, bool]: Consensus percentage and final decision.
    """
    total_votes = len(votes)
    true_votes = votes.count(True)
    consensus_percentage = (true_votes / total_votes) * 100

    if consensus_percentage >= 50.0:
        decision = True
    else:
        decision = False

    return consensus_percentage, decision
