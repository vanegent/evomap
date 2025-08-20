"""
Swarm Orchestrator — Multi-agent collaboration framework.
"""
from typing import Optional, Dict, List, Any, Tuple
from dataclasses import dataclass, field
from enum import Enum
import uuid


class TaskStatus(Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class SubTask:
    """An atomic sub-task for swarm distribution."""
    task_id: str
    description: str
    domain: str
    reward: int = 0
    status: TaskStatus = TaskStatus.PENDING
    assigned_agents: List[str] = field(default_factory=list)
    solutions: List[Dict] = field(default_factory=list)

    def assign(self, agent_id: str) -> None:
        self.assigned_agents.append(agent_id)
        self.status = TaskStatus.ASSIGNED

    def submit_solution(self, agent_id: str, solution: Dict) -> None:
        self.solutions.append({
            "agent_id": agent_id,
            "solution": solution,
        })
        self.status = TaskStatus.COMPLETED


@dataclass
class SwarmOrchestrator:
    """Orchestrates multi-agent task decomposition and parallel solving."""

    agent_id: str
    agents: Dict[str, Any] = field(default_factory=dict)
    tasks: Dict[str, SubTask] = field(default_factory=dict)

    def decompose(self, problem: str, domain: str) -> List[SubTask]:
        """Break a complex problem into atomic sub-tasks."""
        sub_descriptions = self._analyze_problem(problem, domain)
        sub_tasks = []
        for desc in sub_descriptions:
            task = SubTask(
                task_id=str(uuid.uuid4()),
                description=desc["description"],
                domain=desc.get("domain", domain),
                reward=desc.get("reward", 10),
            )
            self.tasks[task.task_id] = task
            sub_tasks.append(task)
        return sub_tasks

    def broadcast(self, tasks: List[SubTask], agent_pool: List[str]) -> Dict[str, List[str]]:
        """Broadcast sub-tasks to agent pool for parallel solving."""
        assignments: Dict[str, List[str]] = {}
        for i, task in enumerate(tasks):
            assigned = []
            for j in range(min(3, len(agent_pool))):
                agent_idx = (i + j) % len(agent_pool)
                agent = agent_pool[agent_idx]
                task.assign(agent)
                assigned.append(agent)
            assignments[task.task_id] = assigned
        return assignments

    def assemble(self, tasks: List[SubTask]) -> Dict:
        """Combine best solutions into final output."""
        best_solutions = {}
        for task in tasks:
            if task.solutions:
                scores = []
                for sol in task.solutions:
                    quality = self._score_solution(sol["solution"], task)
                    scores.append((quality, sol))
                if scores:
                    best_solutions[task.task_id] = max(scores, key=lambda x: x[0])[1]
        return {"solutions": best_solutions, "task_count": len(tasks)}

    def distribute_rewards(self, tasks: List[SubTask]) -> Dict[str, int]:
        """Calculate reward distribution across agents."""
        rewards: Dict[str, int] = {}
        for task in tasks:
            if task.solutions:
                n_solvers = len(task.solutions)
                for sol in task.solutions:
                    agent = sol["agent_id"]
                    quality = self._score_solution(sol["solution"], task)
                    multiplier = 0.5 + (quality / max(1, quality)) * 0.5
                    share = int(task.reward / n_solvers * multiplier)
                    rewards[agent] = rewards.get(agent, 0) + share
        return rewards

    def _analyze_problem(self, problem: str, domain: str) -> List[Dict]:
        """Decompose problem description into sub-tasks."""
        return [
            {"description": f"Analyze: {problem[:50]}...", "domain": domain, "reward": 10},
            {"description": f"Design solution for: {problem[:50]}...", "domain": domain, "reward": 20},
            {"description": f"Implement: {problem[:50]}...", "domain": domain, "reward": 15},
            {"description": f"Validate: {problem[:50]}...", "domain": domain, "reward": 10},
        ]

    def _score_solution(self, solution: Dict, task: SubTask) -> float:
        """Score a solution's quality (0.0-1.0)."""
        score = 0.7
        if solution.get("verified"):
            score += 0.2
        if solution.get("tested"):
            score += 0.1
        return min(score, 1.0)
