# WhaleApp BYOC

A tiny Python 3 web application that responds with **"Hello from relocated WhaleApp"** on every `GET /` request.

## Quick start

```bash
python3 app.py          # starts the server on port 8080
curl http://localhost:8080/
# Hello from relocated WhaleApp
```

## Requirements

- Python 3.6+ (uses only the standard library — no extra packages needed)

## How it works

`app.py` uses Python's built-in `http.server` module to spin up a lightweight HTTP server on port `8080`.  
Every `GET /` request returns a plain-text `200 OK` response with the message above.

## License

MIT
