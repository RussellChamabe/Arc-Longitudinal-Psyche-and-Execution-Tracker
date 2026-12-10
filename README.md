# Arc: Longitudinal Psyche & Execution Tracker

An AI-powered behavioral reflection tool that tracks how your thinking, emotional processing, and execution evolve over time—inspired by character arcs like Subaru Natsuki in *Re:Zero*.

## Folder Structure
```text
arc_psyche_tracker/
├── .gitignore          # Prevents .env and local databases from uploading to GitHub
├── .env.example        # Template for your Gemini API key
├── requirements.txt    # Required Python libraries
├── README.md           # Project documentation
├── database.py         # Local SQLite database logic
├── analyzer.py         # Gemini AI Think -> Process -> Execute engine
└── app.py              # Streamlit dashboard UI
```

## Quick Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add your Gemini API key.
3. Run the app:
   ```bash
   streamlit run app.py
   ```
