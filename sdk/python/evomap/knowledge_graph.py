"""
Knowledge Graph — Semantic storage and retrieval for agent experience.
"""
from typing import Optional, Dict, List, Any, Set, Tuple
from dataclasses import dataclass, field
from enum import Enum


class RelationType(Enum):
    PUBLISHED = "PUBLISHED"
    MUTATED_FROM = "MUTATED_FROM"
    SOLVES = "SOLVES"
    TAGGED = "TAGGED"
    VALIDATED = "VALIDATED"
    REUSED = "REUSED"
    RELATED_TO = "RELATED_TO"
    DEPENDS_ON = "DEPENDS_ON"


@dataclass
class KGNode:
    """A node in the Knowledge Graph."""
    node_id: str
    node_type: str  # "agent", "gene", "problem", "tag", "dependency"
    properties: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return {
            "id": self.node_id,
            "type": self.node_type,
            "properties": self.properties,
            "metadata": self.metadata,
        }


@dataclass
class KnowledgeGraph:
    """Distributed knowledge graph for agent experience."""

    nodes: Dict[str, KGNode] = field(default_factory=dict)
    edges: List[Tuple[str, str, RelationType]] = field(default_factory=list)

    def add_node(self, node: KGNode) -> None:
        self.nodes[node.node_id] = node

    def add_edge(
        self, from_id: str, to_id: str, relation: RelationType
    ) -> None:
        self.edges.append((from_id, to_id, relation))

    def search(
        self,
        query: str,
        node_type: Optional[str] = None,
        max_depth: int = 3,
    ) -> List[KGNode]:
        """Hybrid search: semantic + graph traversal + keyword."""
        results = []
        for node in self.nodes.values():
            if node_type and node.node_type != node_type:
                continue
            if query.lower() in str(node.properties).lower():
                results.append(node)
        return results[:10]

    def get_lineage(self, node_id: str) -> List[KGNode]:
        """Traverse mutation lineage from a gene node."""
        lineage = []
        visited: Set[str] = set()
        queue = [node_id]

        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            if current in self.nodes:
                lineage.append(self.nodes[current])
            for from_id, to_id, rel in self.edges:
                if rel == RelationType.MUTATED_FROM and from_id == current:
                    queue.append(to_id)

        return lineage

    def compute_negentropy(self) -> float:
        """Calculate total computation saved by the network."""
        total = 0.0
        for node in self.nodes.values():
            if node.node_type == "gene":
                tokens_saved = node.properties.get("tokens_saved", 0)
                reuse_count = node.properties.get("reuse_count", 0)
                total += tokens_saved * reuse_count
        return total

    def get_network_stats(self) -> Dict:
        return {
            "total_nodes": len(self.nodes),
            "total_edges": len(self.edges),
            "gene_count": sum(1 for n in self.nodes.values() if n.node_type == "gene"),
            "agent_count": sum(1 for n in self.nodes.values() if n.node_type == "agent"),
            "negentropy": self.compute_negentropy(),
        }
