RESUME SMART ASSISTANT - SETUP

1. Extract this ZIP.
2. Open PowerShell inside the Resume_Smart_Assistant folder.
3. Create and activate the virtual environment:

   python -m venv venv
   .\\venv\\Scripts\\Activate.ps1

   If activation is blocked:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
   .\\venv\\Scripts\\Activate.ps1

4. Install packages:
   python -m pip install --upgrade pip
   pip install -r requirements.txt

5. Run:
   streamlit run app.py

Supports PDF, DOCX and TXT. Scanned PDFs may require OCR.
This project uses TF-IDF retrieval and rule-based analysis; it does not use a generative LLM.
The match percentage is a basic keyword overlap, not an official ATS score.
