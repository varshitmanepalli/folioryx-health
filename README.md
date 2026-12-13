# Folioryx Health

Folioryx Health is a healthcare document workspace and the first project in the Folioryx model family. The local prototype extracts and previews text from PDF, DOCX, TXT, and Markdown files. Use the built-in synthetic sample to try it. Uploads are processed on the local machine and the app keeps no persistent copy. The prototype accepts files up to 10 MiB and PDFs up to 100 pages. Scanned pages need OCR, which is planned.

The Flask app keeps document extraction separate from the interface. The planned document pipeline will add OCR, retrieval over long documents, and source references for answers produced by **Folioryx Health Instruct**. The [Colab notebook](notebooks/folioryx-health-instruct.ipynb) defines the working layout for fine-tuning, evaluation, and export. Its planned Hugging Face model ID is `varshitmaester/folioryx-health-instruct`.

## Run locally

From the project directory in PowerShell with Python 3 installed:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app folioryx run
```

Open [the local workspace](http://127.0.0.1:5000) and select **Try sample** or upload a synthetic or de-identified document. To open the training scaffold, choose **File → Upload notebook** in [Google Colab](https://colab.research.google.com/) and select `notebooks/folioryx-health-instruct.ipynb`.
