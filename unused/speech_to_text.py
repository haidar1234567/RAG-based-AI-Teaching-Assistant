import whisper
import json

model = whisper.load_model("base")

result = model.transcribe(audio = "C:\\Users\\acer\\AI Teaching Assistance\\audios\\12_Exercise_1_-_Pure_HTML_Media_Player.mp3", 
                          language="hi",
                          task="translate",
                           word_timestamps=False )

 
chunks = []
for segment in result["segments"]:
    chunks.append({"start": segment["start"], "end": segment["end"], "text": segment["text"]})

print(chunks)

with open("output.json", "w") as f:
    json.dump(chunks,f)
    
print(result)    
