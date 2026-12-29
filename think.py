from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage,HumanMessage


LLM=ChatOllama(
    model="qwen3:8b",
    temperature=0,
    reasoning=False
)
system_message = SystemMessage(
    content="You are Jarvis. Answer clearly in simple English "
)

question="open safari"
human_message = HumanMessage(content=question)
result=LLM.invoke([system_message,human_message])

print(result.content)