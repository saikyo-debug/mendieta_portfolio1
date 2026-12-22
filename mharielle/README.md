# Mharielle Mendieta - Web Portfolio

Flask portfolio site. All content lives in `data.py`; the template and styles do the rest.

## Run locally
```
python -m venv venv
venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Deploy (Render)
Build command: `pip install -r requirements.txt`
Start command: `gunicorn app:app`
