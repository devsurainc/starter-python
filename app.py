from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return "Hello from Flask on Devsura. Edit app.py and run `sura deploy`."


@app.get("/health")
def health():
    return "ok"
