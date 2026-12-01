# converts the video to mp3
import os
import subprocess

files = os.listdir("Videos_mp4")
for file in files:
    tutorial_number = file.split("#")[1].split("(")[0].strip()  # strip spaces
    filename = file.split("___")[0].strip()  # strip spaces
    print(tutorial_number, filename)
    
    subprocess.run(["ffmpeg", "-i", f"Videos_mp4/{file}", f"audios/{tutorial_number}_{filename}.mp3"])    