# Role Assignment Design in SwarmForge

SwarmForge employs a robust role assignment mechanism to delegate tasks and responsibilities among the swarm of autonomous bots/agents. This design aspect is encapsulated within the `src/swarmforge/role_state_machine.py` module andoling_populated by configuration parsed from `src/swarmforge/spawn_config.py`.

## Role Assignment Process

1. **Configuration Parsing**: The `RoleAssignmentParser` in `src/swarmforge/role_assignment_parser.py` parses the spawn configuration to understand the roles and their desired counts within the swarm.

2. **Role State Machine**: The `RoleStateMachine` in `src/swarmforge/role_state_machine.py` is responsible for managing the role assignment. It maintains the current role distribution, updates it based on agent join/leave events received via the message bus (`src/swarmforge/message_bus_state_machine.py`), and ensures the desired role distribution is achieved.

3. **Agent Role Assignment**: When a new agent joins the swarm, the `RoleStateMachine` assigns it a role based on the current role distribution and the desired counts. If all roles are fully populated, the new agent goes into a standby state until a role becomes available.

4. **Role Rebalancing**: If an agent leaves the swarm, the `RoleStateMachine` reassigns roles if necessary to maintain the desired distribution. This rebalancing ensures optimal utilization of resources and prevents under- or over-provisioning of roles.

5. **Role-based Task Assignment**: Once roles are assigned, other components like `src/swarmforge/backoff_state_machine.py`, `src/swarmforge/consensus_state_machine.py`, and `src/swarmforge/heartbeat_state_machine.py` use these roles to assign tasks, manage consensus, and monitor heartbeats respectively.

## Role Assignment Metrics

The role assignment process is monitored and its performance is reported via `RoleAssignmentStats` in `src/swarmforge/role_assignment_stats.py`. These metrics, along with other swarm-level metrics, feed into the `Scoreboard` module (`src/swarmforge/scoreboard.py`) for overall swarm performance assessment.
