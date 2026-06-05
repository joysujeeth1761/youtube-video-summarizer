import streamlit as st

from src.transcript import get_transcript
from src.chunker import chunk_text
from src.summarizer import summarize_chunk


st.title("YouTube Video Summarizer")

url = st.text_input(
    "Paste YouTube URL"
)

if st.button("Summarize"):

    with st.spinner("Summarizing video..."):

        video_id = url.split("v=")[1]

        text = get_transcript(video_id)

        chunks = chunk_text(text)

        summaries = []

        for chunk in chunks:
            summary = summarize_chunk(chunk)
            summaries.append(summary)

        final_summary = "\n\n".join(summaries)

        st.subheader("Summary")

        st.write(final_summary)

        st.download_button(
            label="Download Summary",
            data=final_summary,
            file_name="summary.txt",
            mime="text/plain"
        )
        