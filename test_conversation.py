from digital_twin.conversation import (
    create_conversation,
    add_message,
    set_current_topic,
    resolve_follow_up
)


# 1. Create a conversation
conversation = create_conversation()

# 2. Store the first user message
add_message(
    conversation,
    "user",
    "Tell me about Asaase Sense."
)

# 3. Set the current topic
set_current_topic(conversation, "Asaase Sense")

# 4. Test follow-up questions
questions = [
    "What technologies does it use?",
    "What are its objectives?",
    "Tell me more about this project.",
    "What is the architecture of that project?"
]

for question in questions:

    resolved_question = resolve_follow_up(
        question,
        conversation
    )

    print("\nOriginal:", question)
    print("Resolved:", resolved_question)

# 5. Display conversation state
print("\nConversation history:")
for message in conversation["history"]:
    print(message)
