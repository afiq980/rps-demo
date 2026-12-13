# Scissors, paper, stone

A small Django app for the class: three buttons, a score, sessions in a signed cookie, no database.

Run it locally:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

Build the container:

```bash
docker build -t rps-demo .
docker run -p 8000:8000 rps-demo
```
