from typing import Dict, Any, Union
import re

def parse_role_assignment(config_data: Dict[str, Any]) -> Dict[str, Any]:
    """Parse role assignment configuration data and introduce consensus scoring.

    Scores are expected to be in the format 'role1:0.5:3,role2:0.3:2,role3:0.2:1'.
    Agents are expected to be in the format 'agent1,agent2,agent3'.
    The third value in the score represents the number of consensus votes needed for that role.
    """
    role_scores = config_data.get('role_scores', '')
    agents = config_data.get('agents', '')

    role_scores_regex = re.compile(r'^(\w+:\d+(?:\.\d+)?:\d+)(,\w+:\d+(?:\.\d+)?:\d+)*$')
    agents_regex = re.compile(r'^(\w+,)*\w+$')

    if not role_scores_regex.match(role_scores):
        raise ValueError("Invalid role scores format. Expected 'role1:0.5:3,role2:0.3:2,role3:0.2:1'")

    if not agents_regex.match(agents):
        raise ValueError("Invalid agents format. Expected 'agent1,agent2,agent3'")

    config_data['role_scores'] = {
        role: {
            'weight': float(score.split(':')[0]),
            'consensus': int(score.split(':')[2])
        } for role, score in [s.split(':') for s in role_scores.split(',')]
    }
    config_data['agents'] = agents.split(',')

    return config_data
