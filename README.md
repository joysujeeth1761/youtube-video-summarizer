# YouTube Video Summarizer

## Project Overview

A Streamlit-based AI application that generates concise summaries of YouTube videos using transcript extraction and transformer-based Natural Language Processing (NLP) models.

The application automatically fetches a video's transcript, splits long transcripts into manageable chunks, summarizes each chunk using Facebook's BART model, and combines the results into a final summary.

This project was built to learn practical AI engineering concepts such as API integration, text preprocessing, transformer models, web app deployment, and version control using Git and GitHub.

---

## Features

* Extract transcripts from YouTube videos
* Handle long videos through text chunking
* Generate summaries using Hugging Face Transformers
* Summarize all transcript chunks instead of only the first section
* Interactive Streamlit web interface
* Download generated summaries as a text file
* Error handling for invalid URLs and unavailable transcripts
* Loading spinner for improved user experience

---

## Tech Stack

### Programming Language

* Python

### Libraries & Frameworks

* Streamlit
* Hugging Face Transformers
* PyTorch
* YouTube Transcript API

### Development Tools

* Git
* GitHub
* Virtual Environment (venv)

---

## Project Workflow

YouTube URL
↓
Transcript Extraction
↓
Text Chunking
↓
BART Summarization
↓
Combine Chunk Summaries
↓
Display Summary
↓
Download Summary

---

## Installation

### Clone Repository

```bash
git clone https://github.com/joysujeeth1761/youtube-video-summarizer.git
cd youtube-video-summarizer
```

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python -m streamlit run app.py
```

---

## Usage

1. Launch the Streamlit application.
2. Paste a YouTube video URL.
3. Click **Summarize**.
4. Wait for transcript extraction and summarization.
5. View the generated summary.
6. Download the summary as a text file.

---

## Example Use Cases

* Summarizing educational lectures
* Reviewing conference talks
* Extracting key points from interviews
* Creating quick notes from long videos
* Learning AI/NLP workflows

---




Example:

<img width="1280" height="1116" alt="WhatsApp Image 2026-06-05 at 21 02 25" src="https://github.com/user-attachments/assets/901b1f9f-f4b6-48e2-b2b4-5c4a4ff45208" />



## Future Improvements

* Support YouTube Shorts URLs
* Bullet-point summaries
* Multi-language summarization
* PDF export
* Gemini/OpenAI API integration
* Topic extraction and keyword generation

---

## Author

Joy Sujeeth

GitHub: https://github.com/joysujeeth1761
