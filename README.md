# ResumeIQ

ResumeIQ is a Flask resume analyzer that reads a PDF resume, compares its
skills against several technical career paths, and presents a personalized
role-match report.

## Features

- PDF resume upload
- Skill extraction from resume text
- Role-match scoring
- Missing-skill recommendations
- Responsive dashboard-style interface

## Run Locally

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Start the application:

   ```powershell
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

## Project Structure

```text
Resumeanalyser/
|-- app.py
|-- requirements.txt
|-- static/
|   `-- styles.css
|-- templates/
|   |-- index.html
|   `-- result.html
`-- uploads/
    `-- .gitkeep
```

Uploaded resumes are intentionally excluded from Git.
