from langchain_core.messages import HumanMessage
from src.conversation_manager import ConversationManager
from src.llm_service import LLMService

conversation_manager = ConversationManager()
llm_service = LLMService()

conversation_id = conversation_manager.create_conversation()

print("Chatbot is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chatbot! GoodBye")
        break
    
    conversation_manager.add_message(
        conversation_id,
        HumanMessage(content=user_input)
    )
    messages = conversation_manager.get_history(conversation_id)
    response = llm_service.generate_response(messages)

    conversation_manager.add_message(conversation_id, response)

    conversation_manager.trim_history(
        conversation_id,
        max_messages=4
    )

    print(f"Bot: {response.content}\n")


