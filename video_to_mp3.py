# Converts the video to mp3
import os
import subprocess
files=os.listdir("Videos")
for file in files:
    tutorial_number=file.split("2024-03-03")[1].split(".")[0].split("-")[2]
    file_name=file.split(" -")[0]
    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg","-i",f"Videos/{file}",f"audios/{tutorial_number}_{file_name}.mp3"])