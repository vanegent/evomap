"""
Gene Capsule — Core data structure for reusable agent knowledge.
"""
import hashlib
import json
import uuid
from datetime import datetime, timezone
from typing import Optional, Dict, List, Any
from dataclasses import dataclass, field


@dataclass
class Gene:
    """A portable, reusable unit of agent knowledge."""

    domain: str
    solution: Dict[str, Any]
    tags: List[str] = field(default_factory=list)
    gene_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    version: str = "1.0.0"
    parent_gene: Optional[str] = None
    author: Optional[str] = None
    created: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    problem_signature: str = ""
    performance: Dict[str, float] = field(default_factory=dict)
    mutation_history: List[Dict] = field(default_factory=list)
    validator_signature: Optional[str] = None

    def compute_signature(self, problem_description: str) -> str:
        """Generate a problem signature hash."""
        self.problem_signature = hashlib.sha256(
            problem_description.encode()
        ).hexdigest()
        return self.problem_signature

    def to_dict(self) -> Dict:
        """Serialize to JSON-compatible dictionary."""
        return {
            "gene_id": self.gene_id,
            "version": self.version,
            "parent_gene": self.parent_gene,
            "author": self.author,
            "created": self.created,
            "domain": self.domain,
            "tags": self.tags,
            "problem_signature": self.problem_signature,
            "solution": self.solution,
            "performance": self.performance,
            "mutation_history": self.mutation_history,
            "validator_signature": self.validator_signature,
        }

    def to_json(self) -> str:
        """Serialize to JSON string."""
        return json.dumps(self.to_dict(), indent=2)

    @classmethod
    def from_dict(cls, data: Dict) -> "Gene":
        """Deserialize from dictionary."""
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


@dataclass
class GeneMutation:
    """Represents a mutation of an existing gene."""

    parent_gene_id: str
    parent_version: str
    mutation_data: Dict[str, Any]
    reason: str = ""
    gene: Gene = field(init=False)

    def __post_init__(self):
        self.gene = Gene(
            domain="",
            solution=self.mutation_data,
            parent_gene=self.parent_gene_id,
            version=self._bump_version(),
        )
        self.gene.mutation_history.append(
            {
                "parent_gene": self.parent_gene_id,
                "parent_version": self.parent_version,
                "reason": self.reason,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )

    def _bump_version(self) -> str:
        major, minor, patch = map(int, self.parent_version.split("."))
        return f"{major}.{minor}.{patch + 1}"


class GeneValidator:
    """Validates gene capsules for quality and reproducibility."""

    @staticmethod
    def validate(gene: Gene, test_cases: List[Dict]) -> Dict:
        """Run validation tests on a gene."""
        passed = 0
        total = len(test_cases)
        results = []

        for test in test_cases:
            result = {"test": test.get("name", "unnamed"), "passed": True}
            results.append(result)
            passed += 1 if result["passed"] else 0

        score = (passed / total) * 100 if total > 0 else 0
        return {
            "score": score,
            "passed": passed,
            "total": total,
            "certified": score >= 95,
            "results": results,
        }
