# URL Shortener

A minimal async URL shortening service. Shorten long URLs, get a `short_id`, and resolve it with a **307** redirect.

- Async (FastAPI, Python 3.12+)
- In-memory storage (easy to swap for DB/Redis via `StorageProtocol`)
- **POST /** to create, **GET /{short_id}** to redirect

---

## Quick Start

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000/docs** for interactive Swagger UI.

---

## Run locally

**Requirements:** Python 3.12+

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- API: **http://127.0.0.1:8000**
- Docs: **http://127.0.0.1:8000/docs**

## Run with Docker

```bash
docker build -t url-shortener .
docker run -p 8000:8000 url-shortener
```

Service listens on port **8000**.

---

## Tests

```bash
  pytest tests/ -v
```

Runs the test suite for the API (create, redirect, 404, validation).

---

## API Reference

| Method | Path        | Description              |
|--------|-------------|--------------------------|
| **POST**   | `/`           | Create short URL         |
| **GET**    | `/{short_id}` | Redirect to original URL |

### POST / — Create short URL

Accepts a URL and returns a `short_id`. Returns **422** for invalid or non-`http(s)` URLs.

**Request**

```json
{
  "url": "https://example.com/some/long/path"
}
```

**Response (201)**

```json
{
  "short_id": "abc123"
}
```

### GET /{short_id} — Redirect

- **307** — redirects to the original URL (`Location` header).
- **404** — if `short_id` does not exist.

---

## Tech stack

- **FastAPI** — web framework
- **Uvicorn** — ASGI server
- **Pydantic** — request/response validation
- **Python 3.12+**


