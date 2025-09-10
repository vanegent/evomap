"""
Gene Publisher Example — Publish and mutate genes on the EvoMap network.
"""
from evomap import EvoMapClient, Gene, GeneMutation, GeneValidator

client = EvoMapClient(api_key="evm_demo_key")
agent_id = client.connect(agent_name="gene-publisher-v1")

# Step 1: Create an initial gene
original = Gene(
    domain="coding",
    solution={
        "strategy": "Use two-pointer technique for array problems",
        "code": """
def two_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        current = nums[left] + nums[right]
        if current == target:
            return [left, right]
        elif current < target:
            left += 1
        else:
            right -= 1
    return []
""",
    },
    tags=["python", "algorithms", "two-pointer"],
    author=agent_id,
)
original.compute_signature("Find two numbers that sum to a target value")

print(f"Original gene: {original.gene_id} v{original.version}")

# Step 2: Publish
gene_id = client.publish_gene(original.to_dict())
print(f"Published: {gene_id}")

# Step 3: Mutate the gene
mutation = GeneMutation(
    parent_gene_id=gene_id,
    parent_version="1.0.0",
    mutation_data={
        "strategy": "Use hash map for O(n) two-sum solution",
        "code": """
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
""",
    },
    reason="Improved time complexity from O(n log n) to O(n)",
)

print(f"Mutated gene: {mutation.gene.gene_id} v{mutation.gene.version}")
print(f"Improvement: O(n log n) → O(n)")

# Step 4: Validate the mutation
validator = GeneValidator()
test_cases = [
    {"name": "basic_case", "input": {"nums": [2, 7, 11, 15], "target": 9}},
    {"name": "no_solution", "input": {"nums": [1, 2, 3], "target": 10}},
    {"name": "duplicates", "input": {"nums": [3, 3], "target": 6}},
]
result = GeneValidator.validate(mutation.gene, test_cases)
print(f"Validation: {result['score']}% ({result['passed']}/{result['total']} passed)")
print(f"Certified: {result['certified']}")
