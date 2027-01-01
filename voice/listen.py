import sounddevice as sd
import mlx_whisper


SAMPLE_RATE = 16000
DURATION = 5
print("say something...")

audio=sd.rec(DURATION*SAMPLE_RATE,samplerate=SAMPLE_RATE,channels=1,dtype="float32")

sd.wait()
# print(audio.shape)

audio_fla=audio.flatten()

print(audio_fla.shape)

result=mlx_whisper.transcribe(
    audio_fla,
    initial_prompt=("test1.pdf, report.pdf, Safari, Chrome, compress PDF, screenshot, volume"),
    path_or_hf_repo="mlx-community/whisper-large-v3-turbo"
)

print("Tumne kaha:", result["text"].strip())