from langchain.agents import create_agent
from tools import TOOL_LIST
from langchain.chat_models import init_chat_model

from dotenv import load_dotenv
load_dotenv()

# Initialize the Groq LLM
groq_llm = init_chat_model(
    "openai/gpt-oss-20b",
    model_provider="groq",
    max_tokens=100,
    temperature=0,
)

# Create the agent
agent = create_agent(
    model=groq_llm,
    tools=TOOL_LIST,
)

def get_groq_response(question: str) -> str:
    """
    Get a response from the Groq agent for the given question.

    Args:
        question (str): The user's question.

    Returns:
        str: The agent's response content.
    """
    try:
        response = agent.invoke({"messages": [{"role": "user", "content": question}]})
        return response["messages"][-1].content
    except Exception as e:
        raise RuntimeError(f"Error invoking Groq agent: {str(e)}")

# Removed the interactive loop for API usage