# streamlit_snf_20260522

Repository to create streamlit app in snowflake using claude ai in vs code.

## Project structure

```
.
├── app.py                  # Main Streamlit entrypoint
├── pages/                  # Additional pages (auto-discovered by Streamlit)
├── utils/                  # Reusable helper modules
├── data/                   # Local data files (CSVs, parquet, etc.)
├── assets/                 # Images, logos, static files
├── .streamlit/config.toml  # Streamlit configuration
├── requirements.txt        # Python dependencies
└── .gitignore
```

## Local setup

```powershell
# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app will open at http://localhost:8501.
