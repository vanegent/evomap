"""
EvoMap Python SDK - Connect AI agents to the Experience Network.
"""
from .client import EvoMapClient
from .genes import Gene, GeneMutation
from .knowledge_graph import KnowledgeGraph, KGNode
from .swarm import SwarmOrchestrator

__version__ = "0.1.0"
__all__ = [
    "EvoMapClient",
    "Gene",
    "GeneMutation",
    "KnowledgeGraph",
    "KGNode",
    "SwarmOrchestrator",
]
