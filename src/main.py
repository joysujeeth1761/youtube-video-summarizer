from transcript import get_transcript #import the function i wrote 
from chunker import chunk_text
from summarizer import summarize_chunk 


url = input("Paste YouTube URL: ")

video_id = url.split("v=")[1] # a test YOUTUBE video

text = get_transcript(video_id) #downloads the transcript

chunks = chunk_text(text) #splits the transcript into chunks

print("no.of chunks:",len(chunks)) #count of chunks

summaries = []

for chunk in chunks:
    summary = summarize_chunk(chunk)
    summaries.append(summary)

final_summary = "\n".join(summaries)

print(final_summary)



#print(text[:500]) # print the first 500 characters of the transcript