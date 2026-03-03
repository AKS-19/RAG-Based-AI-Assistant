import whisper
import json
import os
model = whisper.load_model("base")
audios=os.listdir("audios")
for audio in audios:
    number=audio.split("_")[0]
    title="06_Deque in JCF.mp3".split("_")[1]
    result=model.transcribe(audio="audios/06_Deque in JCF.mp3",language="hi",task="translate",word_timestamps=False)  
    chunks=[]
    for segment in result["segments"]:
        chunks.append({"number":number,"title":title,"start":segment["start"],"end":segment["end"],"text":segment["text"]})
    print(chunks)
    chunks_with_metadata={"chunks":chunks, "text":result["text"]}
    with open("output.json", "w") as f:
        json.dump(chunks_with_metadata,f)
