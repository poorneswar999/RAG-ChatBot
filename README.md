# AskMyPDF | Codegnan Open Saturday Episode 06

Use Python 3.11. From this folder in Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Set GROQ_API_KEY in .env (free key from console.groq.com), or GEMINI_API_KEY using your Google AI Studio key; Groq is used when both are set. Set GEMINI_MODEL to an available model if the default is unavailable. Never commit the key. The first embedding run downloads model weights; warm up before class. Use only public or synthetic PDFs: retrieved passages are sent to the LLM provider.

Run demos sequentially (each is independent):

```powershell
.\.venv\Scripts\python demo.py 1
.\.venv\Scripts\python demo.py 2
.\.venv\Scripts\python demo.py 3
.\.venv\Scripts\python demo.py 4
.\.venv\Scripts\python demo.py 5
.\.venv\Scripts\python demo.py 6
.\.venv\Scripts\python demo.py 7
.\.venv\Scripts\python demo.py 8
.\.venv\Scripts\python demo.py 9
.\.venv\Scripts\python -m streamlit run app.py
```

Steps 2-8 do not need an API key. Upload sample.pdf in the app and click Build knowledge base. Try: What attendance is required? (75%); How many books can I borrow? (three); What is the college bus fee? (not in document). Inspect the retrieved evidence and vary Top-K. Short PDFs (about 15 pages or less) are sent whole, so summaries work; longer PDFs use hybrid search (vector + keyword) over the Top-K passages, so ask specific questions. Each student needs their own free Groq key: the free tier allows about 8,000 tokens per minute per key. The displayed chat history is not sent as conversation context; ask standalone questions. Vector storage is temporary. Citations are model-generated and should be verified against displayed evidence. Scanned PDFs require OCR, not included. No authentication or production security guarantees.

Suggested timing: 10 minutes setup, 15 PDF/chunking, 20 embeddings/similarity, 20 vector retrieval, 20 generation, 25 app and testing. Preinstall dependencies and check API quotas before class.
