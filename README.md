# Simple Django Portfolio

A local portfolio website built with Django for the backend and HTML, CSS, and
JavaScript for the frontend.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Customize

Edit `portfolio_app/views.py` to change your name, role, skills, and projects.
Edit `portfolio_app/templates/portfolio_app/index.html` for page markup and
`portfolio_app/static/portfolio_app/css/style.css` for styles.
