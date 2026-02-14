from langchain.agents import create_agent
from tools import TOOL_LIST
from langchain_groq import ChatGroq
from langchain.chat_models import init_chat_model

from dotenv import load_dotenv
load_dotenv()

#groq_llm =ChatGroq(model="openai/gpt-oss-20b")

groq_llm = init_chat_model(
    "openai/gpt-oss-20b",
    model_provider="groq",
    max_tokens=100,
    temperature=0,
)



agent = create_agent(
    model =groq_llm,
    tools = TOOL_LIST,
    
)

while True:
    print("\n\n-------------------------------------------")
    ques= input("ask your question (q to queit):")
    print("\n\n")
    if ques.lower() == "q":
        break


    response = agent.invoke({"messages": [{"role": "user", "content": ques}]})
    print(response["messages"][-1].content)