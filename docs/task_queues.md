# Task Queues in SwarmForge

Task queues in SwarmForge play a crucial role in managing and distributing tasks among the swarm of autonomous bots/agents. Here's a design overview of how they work:

1. **Task Queue State Machine (src/swarmforge/task_queue_state_machine.py)**: The core of the task queue system, this state machine handles the state transitions of tasks. It ensures that tasks flow from one state to another (e.g., `NEW`, `IN_PROGRESS`, `COMPLETED`, `FAILED`) based on defined rules and events.

2. **Task Queue Event Emitter (src/swarmforge/task_queue_event_emitter.py)**: This module facilitates communication between the state machine and other components. It emits events when tasks change state, allowing other parts of the system to react to these changes.

3. **Task Queue Cache (src/swarmforge/task_queue_cache.py)**: To efficiently manage tasks, SwarmForge uses a caching system. This module stores tasks in memory, providing fast access and retrieval based on task identifiers or other query parameters.

4. **Task Queue Normalization (src/swarmforge/task_queue_normalization.py)**: To ensure consistency and interoperability, tasks are normalized before being enqueued or dequeued. This process converts tasks into a standardized format, smoothing out differences between task representations in different parts of the system.

5. **Message Bus (src/swarmforge/message_bus.py)**: Task queues use the message bus to communicate with other swarm components. Tasks are placed on the message bus as messages, where they can be picked up by available agents. The message bus allows tasks to be distributed and processed in parallel, improving overall swarm throughput.

6. **Backoff Strategy (src/swarmforge/backoff_strategy.py)**: When trying to process a task, agents may encounter errors or failures. The backoff strategy dictates how agents should react to these situations. It defines a policy for retrying tasks after a certain delay, with delays increasing exponentially with each failed attempt to prevent overwhelming the system with failed tasks.

7. **Throughput Calculator (src/swarmforge/throughput_calculator.py)**: To monitor the health and performance of the task queue system, SwarmForge calculates throughput metrics. This module calculates the rate at which tasks are being processed, providing a key indicator of swarm performance.

Together, these components enable SwarmForge to effectively manage, distribute, and process tasks across a swarm of autonomous agents.
