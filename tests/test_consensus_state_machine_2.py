import pytest
from src.swarmforge.consensus_state_machine_2 import (
    ConsensusStateMachine,
    ConsensusState,
)

def test_init_state():
    csm = ConsensusStateMachine()
    assert csm.state == ConsensusState.INITIAL

def test_transition_to_proposal():
    csm = ConsensusStateMachine()
    csm.transition_to_proposal()
    assert csm.state == ConsensusState.PROPOSAL

def test_transition_to_accept():
    csm = ConsensusStateMachine()
    csm.transition_to_proposal()
    csm.transition_to_accept()
    assert csm.state == ConsensusState.ACCEPT

def test_transition_to_reject():
    csm = ConsensusStateMachine()
    csm.transition_to_proposal()
    csm.transition_to_reject()
    assert csm.state == ConsensusState.REJECT

def test_transition_to_decision():
    csm = ConsensusStateMachine()
    csm.transition_to_proposal()
    csm.transition_to_reject()
    csm.transition_to_decision()
    assert csm.state == ConsensusState.DECISION

def test_invalid_transition():
    csm = ConsensusStateMachine()
    with pytest.raises(ValueError):
        csm._transition(ConsensusState.DECISION)

def test_invalid_transition_2():
    csm = ConsensusStateMachine()
    csm.transition_to_decision()
    with pytest.raises(ValueError):
        csm.transition_to_proposal()
