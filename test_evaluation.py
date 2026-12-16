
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



# Simulate an unsuccessful retrieval
failed_evaluation = {
    "sufficient": False,
    "relevant_results": [],
    "reason": "No sufficiently relevant knowledge was retrieved."
}

retry_decision = select_next_action(
    failed_evaluation,
    attempt=1,
    max_attempts=2,
    has_topic=True
)

print("\nRETRY DECISION:")
print(retry_decision)


# Simulate unsuccessful first retrieval
failed_evaluation = {
    "sufficient": False,
    "relevant_results": [],
    "reason": "No sufficiently relevant knowledge was retrieved."
}

# First attempt: should retry
first_decision = select_next_action(
    failed_evaluation,
    attempt=1,
    max_attempts=2,
    has_topic=True
)

print("\nFIRST ATTEMPT:")
print(first_decision)

# Second attempt: should reject
second_decision = select_next_action(
    failed_evaluation,
    attempt=2,
    max_attempts=2,
    has_topic=True
)

print("\nSECOND ATTEMPT:")
print(second_decision)