# MatchLab

What happens when a developer wants to switch careers? MatchLab compares jobs ranked by prior experience with jobs ranked by career intent and explicit constraints. It runs locally on a synthetic catalog using MiniLM, FAISS, FastAPI and SQLite.

![Two rankings for a mobile developer moving into retrieval](docs/workspace.png)

## Public demo

[Open MatchLab](https://nitishchoubey.github.io/MatchLab/) · [Inspect the benchmark](docs/EVALUATION.md)

Try **Mobile to retrieval** and compare the two ranked lists. Change the goal to "Backend engineer building APIs" or select a different profile. Open Evaluation for the saved 12-case comparison.

The hosted demo runs in the browser. Demo inputs use precomputed MiniLM similarities from the Python engine. Custom text loads a quantized MiniLM model from Hugging Face via Transformers.js. Custom scores may differ from Python due to quantization and chunking. PDF.js and Transformers.js load from jsDelivr on demand. The app processes resumes on the device and saves filters only in browser storage. Use Clear history on a shared computer. The optional LLM assistant requires the local version.

To update Pages, run `python -m tools.export_scores` and `python tools/build_pages.py` after rebuilding the benchmark. Commit the regenerated files in docs. GitHub Pages publishes main /docs.

## Run locally

Use Python 3.12. On Windows run `.\start.ps1` from PowerShell. It creates a virtual environment if absent and fetches the model on first use. Alternatively use the following commands from the repository root.

```sh
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell instead: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [the workspace](http://127.0.0.1:8000) or [API docs](http://127.0.0.1:8000/docs). The first search loads the model into memory. No API key is required for search.

## A two-minute demo

1. Start with Mobile to retrieval. Open Why this rank? on each side. The baseline retrieves Android roles even though the user excludes them.
2. Clear the exclusion and compare again to separate the effect of intent from the filter. Change the work mode to remote. Undisclosed pay remains visible with a warning.
3. Save preferences, change the goal and restore the saved version. The current resume stays in the form.
4. Open Evaluation and inspect Frontend to backend. Only one personalized result in the top three matches the labels. Read the [error analysis](docs/EVALUATION.md).

## How ranking works

The encoder averages normalized vectors from 220-token resume chunks and normalizes the result. FAISS IndexFlatIP computes exact cosine similarity on normalized job embeddings. Job vectors live in process memory. The engine scans the full small catalog so filtering cannot discard the only eligible item outside a shortlist.

The baseline sorts by resume similarity. A second variant applies rules before sorting. The personalized score combines goal cosine (65%), resume cosine (25%) and literal skill coverage (10%). Without a goal it uses 80% resume and 20% skills. These are hand-set weights. Scores are comparable within a ranking and have no probabilistic interpretation. Matching text does not establish skill proficiency.

## Reproduce

```sh
python -m pytest -q
python benchmark.py
# Optional end-to-end test with Chrome installed
python -m pip install playwright==1.52.0
python tests/browser_smoke.py
```

The benchmark replaces data/report.json. Refresh Evaluation to see the saved results. On [12 synthetic profiles and 50 fictional jobs](docs/DATA.md), macro precision@3 measured 0.333 for the baseline and 0.778 for personalized ranking. This is a small development benchmark with constructed labels.

## Optional tool calling and privacy

Export MATCHLAB_KEY, MATCHLAB_BASE and MATCHLAB_MODEL as process variables using .env.example for reference. Use a trusted chat completions provider supporting function calls. The assistant sends the current preferences and typed instruction only when requested. It proposes one validated change for review. Complex conditional rules are unsupported. The test suite simulates the provider.

For a single user on localhost only. No authentication or tenant isolation. Saved preference history is shared across local browser sessions and stored in plaintext in memory.sqlite. Clear history removes the saved rows. Resume text is processed locally without application-level persistence. Only use trusted, text-based PDFs (up to 3 MB, eight pages, 20,000 characters). PDF parsing is not sandboxed. There is no OCR, live job feed or application submission.
