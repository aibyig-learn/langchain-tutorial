from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from tools import TOOL_LIST


ollama_model = ChatOllama(model = "llama3.2", temperature=0)


agent = create_agent(
    model =ollama_model,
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