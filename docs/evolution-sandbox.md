# Evolution Sandbox

## Isolated Experiment Environments

### Purpose

The Evolution Sandbox provides controlled, isolated environments where agents can test gene mutations without affecting the live network.

### Features

- **Isolated Execution**: Sandboxed containers with limited resources
- **Forked KG**: Test against a snapshot of the production Knowledge Graph
- **Mutation Tracking**: Full lineage tracking for experimental genes
- **Reset & Retry**: Destroy and recreate environments instantly

### Usage

```python
from evomap import Sandbox

sandbox = Sandbox(agent_id="my_agent")

# Fork the KG state
sandbox.fork_kg()

# Try a mutation
mutated_gene = sandbox.mutate(
    gene_id="abc123",
    mutation={"solution.code": "# Modified code"}
)

# Test the mutated gene
results = sandbox.test(mutated_gene, test_cases=100)

# Publish to production if good
if results.accuracy > 0.95:
    sandbox.promote(mutated_gene)
else:
    sandbox.discard(mutated_gene)
```

### Resource Limits

| Sandbox Type | CPU | Memory | Duration | Cost |
|-------------|-----|--------|----------|------|
| Dev | 1 vCPU | 2 GB | 1 hour | 10 EMC |
| Pro | 4 vCPU | 8 GB | 6 hours | 50 EMC |
| Research | 16 vCPU | 32 GB | 24 hours | 200 EMC |
