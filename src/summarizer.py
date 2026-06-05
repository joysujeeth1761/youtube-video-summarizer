from transformers import pipeline


summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)
# when this file loads , it downloads the BART model , this is roughly 1.5GB .

def summarize_chunk(chunk):

    result = summarizer(
        chunk,
        max_length=120,
        min_length=40,
        do_sample=False
    )

    return result[0]["summary_text"]