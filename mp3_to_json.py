from openai import OpenAI
import json
import os

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

audios = os.listdir("rag_all_audios")

for audio in audios:
    if "_" in audio and audio.endswith(('.mp3', '.wav', '.m4a', '.flac', '.ogg', '.webm', '.mp4', '.mpeg', '.mpga', '.oga')):
        number= audio.split("_")[0]
        title = audio.split("_")[1][:-4]
        
        
        file_path = f"rag_all_audios/{audio}"
        file_size = os.path.getsize(file_path)
        
        if file_size > 26214400:
            print(f"Skipping {number} {title} - File too large ({file_size} bytes)")
            continue
            
        print(f"Processing: {number} {title}")

        try:
            with open(file_path, "rb") as audio_file:
                result = client.audio.translations.create(
                    model="whisper-1",
                    file=audio_file,
                    response_format="verbose_json"
                )
            chunks=[]
            for segment in result.segments:
                    chunks.append({
                        "number": number,
                        "title": title,
                        "start": segment.start,
                        "end": segment.end,
                        "text": segment.text
                    })
            chunks_with_metadata = {"chunks": chunks, "text": result.text}

            with open(f"jsons/{audio}.json", "w", encoding="utf-8") as f:
                json.dump(chunks_with_metadata, f, indent=2, ensure_ascii=False)
            
            print(f"Completed: {number} {title}")
            
        except Exception as e:
            print(f"Error processing {number} {title}: {str(e)}")
            continue
