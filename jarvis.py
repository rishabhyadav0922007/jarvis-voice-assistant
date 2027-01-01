import sounddevice as sd
import mlx_whisper
import subprocess
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage,HumanMessage
from core.agent import app
import time
from langgraph.types import Command
from dotenv import load_dotenv
import os
load_dotenv()

VOICE="Daniel"
SAMPLE_RATE = 16000
DURATION = 10



LLM=ChatOllama(
    model=os.getenv('MODEL'),
    temperature=0.7,
    reasoning=False
)


system_prompt=SystemMessage(
    content="You are Jarvis. Reply in short, simple English."
)


whisper_model="mlx-community/whisper-small-mlx"


def listen():
    print("say...")
    audio = sd.rec(
        DURATION * SAMPLE_RATE,
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
    )
    sd.wait()
    audio_flat = audio.flatten()
    result = mlx_whisper.transcribe(
        audio_flat,
        path_or_hf_repo=whisper_model,
        language="en",
    )
    
    return result["text"].strip()

CONFIG = {"configurable": {"thread_id": "jarvis-1"}}

def think(text):
    result = app.invoke({"messages": [HumanMessage(content=text)]}, CONFIG)

    while result.get("__interrupt__"):
        question = result["__interrupt__"][0].value
        print("Jarvis:-", question)
        speak(question)

        time.sleep(1)
        reply_text = listen()
        print("what you say:-", reply_text)

        if any(w in reply_text.lower() for w in ["yes", "yeah", "confirm"]):
            reply = "yes"
        else:
            reply = "no"

        result = app.invoke(Command(resume=reply), CONFIG)

    return result["messages"][-1].content


def speak(text):
    subprocess.run(
        ["say", "-v", VOICE, text],
        check=True
    )

    
try:
    while True:
        heard = listen()
        print("what you say:-", heard)

        if not heard:
            print("unable to listen what you say.....")
            continue

        if heard.lower().strip(".!? ") in ["stop", "exit", "goodbye"]:
            print("Jarvis:- Goodbye")
            speak("Goodbye")
            break

        try:
            answer = think(heard)
        except Exception as e:
            print("Error:", e)
            answer = "Sorry, something went wrong."

        print("Jarvis:-", answer)
        speak(answer)
        time.sleep(1)

except KeyboardInterrupt:
    print("\nJarvis stopped")




    