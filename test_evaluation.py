
from digital_twin.decision_engine import (
    evaluate_results,
    select_next_action
)


# Simulated retrieval results
results = [
    {
        "heading": "5. Projects",
        "chunk": "Asaase Sense is an environmental intelligence platform.",
        "score": 0.72
    },
    {
        "heading": "4. Technical Skills",
        "chunk": "Python, SQL, and Power BI.",
        "score": 0.18
    }
]


# Step 1: Evaluate retrieval results
evaluation = evaluate_results(results)

print("EVALUATION:")
print(evaluation)


# Step 2: Select the next action
decision = select_next_action(evaluation)

print("\nNEXT ACTION:")
print(decision)
