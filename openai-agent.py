from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools import TOOL_LIST
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
    model="gpt-4o-mini",
    max_tokens=200,
    timeout=30,
)

#ChatOpenAI(model_name="gpt-4o-mini", temperature=0, max_tokens=500, timeout=30)


prompt = "you are a helpful chat assistant which provide direct and to the point response. You also have tool which can be used to get information when required."

agent = create_agent(
    model=model,
    tools = TOOL_LIST,
    system_prompt=prompt,
)

while True:
    print("\n\n-------------------------------------------")
    ques= input("ask your question (q to queit):")
    print("\n\n")
    if ques.lower() == "q":
        break


    response = agent.invoke({"messages": [{"role": "user", "content": ques}]})
    print(response["messages"][-1].content)