
from unittest.mock import patch

from digital_twin.agent import process_question
from digital_twin.conversation import create_conversation


# Simulate retrieval results
failed_results = []

successful_results = [
    {
        "heading": "5.1 Asaase Sense",
        "parent_heading": "5. Projects",
        "chunk": (
            "Asaase Sense is an environmental "
            "data intelligence platform."
        ),
        "content_score": 0.8,
        "heading_score": 0.7,
        "score": 0.75
    }
]


# Simulated knowledge index
knowledge_index = {}

# Existing conversation topic
conversation = create_conversation()
conversation["current_topic"] = "Asaase Sense"


# Track how many times retrieval is called
with patch(
    "digital_twin.agent.retrieve_documents",
    side_effect=[failed_results, successful_results]
) as mock_retriever:

    with patch(
        "digital_twin.agent.generate_response",
        return_value="Asaase Sense is an environmental data intelligence platform."
    ):

        response = process_question(
            "Tell me about it.",
            knowledge_index,
            conversation
        )

print("AGENT RESPONSE:")
print(response)

print("\nRETRIEVAL ATTEMPTS:")
print(mock_retriever.call_count)

print("\nRETRIEVAL QUERIES:")

for call in mock_retriever.call_args_list:
    print(call.args[0])
