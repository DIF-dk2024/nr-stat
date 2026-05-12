# Numerical Dashboard — Render project

Flask wrapper for the existing `Numerical Dashboard — Interactive v13` page.

## What changed

- The original dashboard design and chart/filter functionality are preserved.
- The `Selected links (intersection of all active selections/filters)` block was removed.
- No listing links are rendered on the page.
- `Load sample` and local `Choose File` upload were removed.
- Data files are loaded from the Git repository folder `data/` through a password-activated dropdown.
- The dropdown password is checked on the backend using the Render environment variable `DATA_DROPDOWN_PASSWORD`.

## Project structure

```text
.
├── app.py
├── data/
│   └── OUT_2026-05-12_03-51-04.csv
├── templates/
│   └── index.html
├── requirements.txt
├── Procfile
├── runtime.txt
├── render.yaml
└── .gitignore
```

## Local run

```bash
python -m venv .venv
.venv\Scripts\activate    # Windows
# source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
set DATA_DROPDOWN_PASSWORD=your_password   # Windows CMD
# export DATA_DROPDOWN_PASSWORD=your_password   # macOS/Linux
python app.py
```

Open `http://127.0.0.1:5000`.

For local testing only, if `DATA_DROPDOWN_PASSWORD` is not set, the fallback password is `demo123`.

## Render deployment

1. Create a new GitHub repository.
2. Upload all files from this project to the repository.
3. In Render, create a new **Web Service** from that repository.
4. Use:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
5. Add Render environment variable:
   - `DATA_DROPDOWN_PASSWORD` = your real password
6. Deploy.

## Adding more data files

Add more `.csv` or `.txt` files to the `data/` folder and push to GitHub. After Render redeploys, they will appear in the password-activated dropdown.
