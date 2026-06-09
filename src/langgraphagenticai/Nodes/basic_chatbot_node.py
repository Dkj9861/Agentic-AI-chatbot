from src.langgraphagenticai.state.state import State

class BasicChatbotNode:
    """A basic chatbot node that processes user input and generates a response based on the current state."""
    def __init__(self, state: State):
        self.llm = model

    def process(self, state: State) -> dict:
        """Process the user input and generate a response based on the current state."""
        # For demonstration, we will just echo the user input and include the current state
        return {"messages":self.llm.invoke(state["messages"])}