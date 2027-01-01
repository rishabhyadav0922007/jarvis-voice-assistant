# from langchain_ollama import ChatOllama
# from langchain_core.messages import SystemMessage,HumanMessage
# from dotenv import load_dotenv
# import os
# load_dotenv()
# LLM=ChatOllama(
#     model=os.getenv('MODEL'),
#     temperature=0.7,
#     reasoning=False
# )
# system_message = SystemMessage(
#     content="You are Jarvis. Answer clearly in simple English "
# )

# question="open safari"
# human_message = HumanMessage(content=question)
# result=LLM.invoke([system_message,human_message])

# print(result.content)