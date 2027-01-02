import os 
import subprocess
import tempfile
import ollama
from PIL import Image

VISION_MODEL="qwen3-vl:4b"
MAX_WIDTH=1280

def describe_screen(question):
    path=os.path.join(tempfile.gettempdir(),"jarvis_screen.png")

    try:
        subprocess.run(["screencapture","-x",path],check=True)

        img=Image.open(path)
        if img.width>MAX_WIDTH:
            ratio=MAX_WIDTH/img.width
            img=img.resize((MAX_WIDTH,int(img.height*ratio)))
            img.save(path)


        prompt=question+"Answer in 2 or 3 short sentences."

        response = ollama.chat(
            model=VISION_MODEL,
            messages=[
                {"role": "user", "content": prompt, "images": [path]}
            ],
        )

        return response["message"]["content"]
    except Exception as e:
        return f"Could not read the screen: {e}"
    finally:
        if os.path.exists(path):
            os.remove(path)



if __name__ == "__main__":
    print(describe_screen("What is on my screen?"))