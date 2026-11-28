# Python starter for Devsura

A small Python app, ready to deploy on [Devsura](https://devsura.com). It listens on port 8080 and has a Dockerfile and a `sura.toml`.

## Deploy

Pick **Python** under "Start from" when you create an app on Devsura, or:

```sh
git clone https://github.com/devsurainc/starter-python my-app
cd my-app
sura deploy
```

Connect the repo to your app (its Config tab) and every push deploys.

## Run it locally

```sh
pip install -r requirements.txt && gunicorn --bind 0.0.0.0:8080 app:app
```

Then open http://localhost:8080.
