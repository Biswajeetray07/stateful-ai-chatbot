from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.utils import uuid

class ConversationManager:
    def __init__(self):
        self.conversations={}
    
    def create_conversation(self):
        conversation_id = str(uuid.uuid7())

        self.conversations[conversation_id] = [
            SystemMessage(content = "You are a helpful AI Assistant.")
        ]
        return conversation_id

    def get_history(self, conversation_id):
        if conversation_id not in self.conversations:
            raise ValueError("Conversation not found")
        return self.conversations[conversation_id]

    def add_message(self, conversation_id, message):
        history = self.get_history(conversation_id)
        history.append(message)

    def delete_conversation(self, conversation_id):
        if conversation_id not in self.conversations:
            raise ValueError("Conversation not found")

        del self.conversations[conversation_id]

    def list_conversations(self):
        return list(self.conversations.keys())

    def trim_history(self, conversation_id, max_messages=4):
            history = self.get_history(conversation_id)

            system_message = history[0]
            recent_messages = history[1:][-max_messages:]

            self.conversations[conversation_id] = [
                    system_message,
                    *recent_messages
                ]


# if __name__ == "__main__":

#     manager = ConversationManager()

#     conv1 = manager.create_conversation()
#     conv2 = manager.create_conversation()

#     manager.add_message(conv1, HumanMessage(content="My name is Alice."))
#     manager.add_message(conv1, AIMessage(content="Hello Alice!"))

#     manager.add_message(conv2, HumanMessage(content="My name is Bob."))
#     manager.add_message(conv2, AIMessage(content="Hello Bob!"))

#     print("\n Before Deletion: ", manager.list_conversations())

#     manager.delete_conversation(conv2)
    
#     print("\n After Deletion: ", manager.list_conversations())

    
