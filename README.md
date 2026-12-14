# Folioryx Health

Folioryx Health is a healthcare document intelligence workspace and the first project in the Folioryx model family. The goal is to let users upload healthcare documents, ask questions, request summaries, and extract fields, with page or section references when available.

## Architecture

The current Flask prototype processes uploads locally and keeps no persistent copy. It previews text from PDFs with a text layer, DOCX, and UTF-8 TXT and Markdown. It supports files up to 10 MiB and PDFs up to 100 pages, with a 20,000-character preview.

The planned document pipeline adds OCR for scans and retrieves relevant passages from long documents. **Folioryx Health Instruct** will use those passages to answer requests with source references. The [fine-tuning notebook](notebooks/folioryx-health-instruct.ipynb) tracks the goal, evaluation, and export plan. The base model is pending selection. After fine-tuning an open-source model in Google Colab, the plan is to export it for use in the app and publish it on Hugging Face as `varshitmaester/folioryx-health-instruct`.

## Run locally

Use Python 3.10 or newer. Run these commands from the project directory in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app folioryx run
```

Open [the local workspace](http://127.0.0.1:5000) and select **Try sample**, or upload a synthetic or de-identified document. To open the training notebook, use **File → Upload notebook** in [Google Colab](https://colab.research.google.com/) and select `notebooks/folioryx-health-instruct.ipynb`.

## License

Copyright © 2026 Varshit Manepalli. All rights reserved.
