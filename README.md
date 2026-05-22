# RAG Re-Ranker Demo

A hands-on comparison of plain vector search versus vector search plus a cross-encoder re-ranker, using a PDF document, an open-source embedding model, and IBM watsonx.ai's re-ranker API.

This project is the companion code for the blog post *Why Your RAG Pipeline Needs a Re-Ranker*. The notebook walks through a small but realistic RAG pipeline, shows where vector search fails on its own, and shows the same queries resolved by adding a re-ranker as a second stage.

## What the demo shows

A small PDF (a synthetic Quick Facts document) is split into chunks and embedded with a bi-encoder. Four general-knowledge questions are then run through two pipelines:

1. **Vector search only.** Top-k chunks by cosine similarity. For every question in this demo, vector search puts a *non-answering* chunk at rank 1 — a chunk that introduces the topic but does not state the fact you asked for.
2. **Vector search plus re-ranker.** The top candidates from vector search are sent to IBM watsonx.ai's cross-encoder, which scores each (query, passage) pair jointly and re-orders by true relevance. For every question in this demo, the re-ranker promotes the chunk that actually contains the answer to rank 1.

| Question | Vector ranks the answer at... | Re-ranker promotes the answer to... |
|---|---|---|
| When did World War II end? | rank 2 (vector picks the "deadliest conflict" intro) | rank 1 ("Japan surrendered on the second of September, 1945…") |
| Where is the Great Wall located? | rank 3 (vector picks tourism / construction chunks) | rank 1 ("Stretching across northern China from the east coast…") |
| What language is spoken in Brazil? | rank 2 (vector picks the "largest country with hundreds of millions of speakers" intro) | rank 1 ("Most Brazilians speak Portuguese…") |
| Who wrote the play Romeo and Juliet? | rank 3 (vector picks plot/setting chunks dense with "Romeo and Juliet") | rank 1 ("William Shakespeare composed the play in the mid 1590s…") |

In every case the wrong chunk is *topically* related (it talks about the same thing) but does not state the fact. The re-ranker's job is to tell "discusses the topic" apart from "answers the question."

## Repository layout

```
rag-reranker-demo/
├── README.md                              this file
├── requirements.txt                       Python dependencies
├── .env.example                           template for your credentials
├── .gitignore
├── LICENSE
├── data/
│   └── quick_facts.pdf                    the sample PDF (regenerable)
├── scripts/
│   └── build_sample_pdf.py                regenerates the PDF
└── notebooks/
    └── rag_reranker_demo.ipynb            the main walkthrough
```

## Prerequisites

- Python 3.10 or newer
- An IBM Cloud account with watsonx.ai access. The free trial is enough for this demo.
- A watsonx.ai project (you'll need its project ID)
- An IBM Cloud API key

If you don't have these yet, sign up at https://www.ibm.com/products/watsonx-ai and follow the onboarding to create a project. The IBM docs walk you through generating an API key under "Profile and settings" in IBM Cloud.

## Setup

Clone the repo:

```bash
git clone https://github.com/YOUR_USERNAME/rag-reranker-demo.git
cd rag-reranker-demo
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate          # on Windows: .venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy the env template and fill in your credentials:

```bash
cp .env.example .env
# then edit .env in your editor
```

Your `.env` should look like:

```
WATSONX_APIKEY=your-ibm-cloud-api-key
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_PROJECT_ID=your-watsonx-project-id
```

The `WATSONX_URL` depends on the region where your watsonx.ai project lives. Common values:

- `https://us-south.ml.cloud.ibm.com` (Dallas)
- `https://eu-de.ml.cloud.ibm.com` (Frankfurt)
- `https://eu-gb.ml.cloud.ibm.com` (London)
- `https://jp-tok.ml.cloud.ibm.com` (Tokyo)

## Running the demo

Launch Jupyter:

```bash
jupyter lab        # or: jupyter notebook
```

Open `notebooks/rag_reranker_demo.ipynb` and run the cells in order. The first run downloads the embedding model (~130 MB); subsequent runs use the local cache.

## Regenerating the sample PDF

The PDF is checked into the repo so you don't have to regenerate it. If you want to modify the content (add more chunks, change the failure modes, expand the dataset), edit `scripts/build_sample_pdf.py` and run:

```bash
python scripts/build_sample_pdf.py
```

## Why this PDF and not your own

The four failure modes are designed to be reliably triggered by the chunks in this PDF. A random PDF (a textbook chapter, a Wikipedia export, a legal document) may not trigger them on the first try, which makes the teaching point harder to see.

Once you've seen the pattern with the sample PDF, the natural next step is to swap in your own document and see whether the same lift shows up on your real data.

## Cost note

The watsonx.ai re-ranker is billed per "search unit," where one search unit equals one query reranked against up to 100 documents. The four queries in this notebook (8 candidates each) use 4 search units. At current rates this is a small fraction of a cent. The free trial includes more than enough capacity for repeated experimentation.

## Adapting the demo

Common modifications:

- **Use a different embedding model.** Replace `BAAI/bge-small-en-v1.5` with `text-embedding-3-small` (OpenAI), `intfloat/e5-base-v2`, or any other sentence-transformer.
- **Use a different re-ranker.** watsonx.ai supports several cross-encoder models. You can also swap to Cohere Rerank, Jina Reranker, Voyage Rerank, or self-host `BAAI/bge-reranker-v2-m3`.
- **Add an LLM step.** Pipe the top-3 reranked chunks into a generation model to produce a final answer. The notebook currently stops at retrieval.
- **Try hybrid retrieval.** Combine BM25 with vector search before re-ranking, then watch the candidate diversity grow.

## License

MIT. See `LICENSE`.

## Acknowledgements

Built as the companion code for a blog post on RAG re-ranking. The facts in the sample PDF are real, but the document is a synthetic, minimal corpus designed to show how a re-ranker reliably promotes answer-bearing chunks over topically related distractors.
