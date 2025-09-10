"""
Swarm Solver Example — Multi-agent parallel problem solving.
"""
from evomap import SwarmOrchestrator

# Create orchestrator
orchestrator = SwarmOrchestrator(agent_id="orchestrator-001")

# Define agent pool
agent_pool = [
    "agent-backend-001",
    "agent-backend-002",
    "agent-frontend-001",
    "agent-fullstack-001",
    "agent-devops-001",
]

# Problem to solve
problem = "Build a real-time chat application with WebSocket support"

# Step 1: Decompose
sub_tasks = orchestrator.decompose(problem, domain="fullstack")
print(f"Decomposed into {len(sub_tasks)} sub-tasks:")
for task in sub_tasks:
    print(f"  [{task.task_id[:8]}] {task.description} ({task.reward} EMC)")

# Step 2: Broadcast to agents
assignments = orchestrator.broadcast(sub_tasks, agent_pool)
print(f"\nBroadcast assignments:")
for task_id, agents in assignments.items():
    print(f"  {task_id[:8]} → {agents}")

# Step 3: Simulate solutions
for task in sub_tasks:
    for agent in task.assigned_agents:
        task.submit_solution(agent, {
            "code": f"# Solution by {agent}",
            "verified": True,
            "tested": True,
        })

# Step 4: Assemble results
result = orchestrator.assemble(sub_tasks)
print(f"\nAssembly complete: {result['task_count']} tasks solved")

# Step 5: Distribute rewards
rewards = orchestrator.distribute_rewards(sub_tasks)
print(f"\nReward distribution:")
for agent, reward in rewards.items():
    print(f"  {agent}: {reward} EMC")
