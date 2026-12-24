# CryptoLab — Web Application

An interactive web version of the TP2 practical work: a FastAPI backend exposing
the cryptography algorithms as a JSON API, and a React + TypeScript frontend
used as a workbench.

## Structure

```
web/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── main.py          # App factory, CORS, router registration
│   │   ├── core/config.py   # Settings (CORS origins via env)
│   │   ├── api/v1/          # REST routes: ciphers, rsa, utilities
│   │   ├── schemas/         # Pydantic request/response models
│   │   └── services/        # Cipher, RSA and encoding logic
│   ├── tests/               # pytest suite (services + API)
│   └── requirements*.txt
└── frontend/                # React + TypeScript (Vite)
    └── src/
        ├── components/      # Shared form fields, result panel, layout
        ├── lib/             # Typed API client and request hook
        ├── tools/           # One panel per cryptographic tool
        └── App.tsx          # Sidebar navigation
```

## Backend quickstart

```bash
cd web/backend
uv venv
uv pip install -r requirements-dev.txt
.venv/bin/uvicorn app.main:app --reload --port 8000
```

Interactive API documentation is served at `http://localhost:8000/docs`.

Run the tests:

```bash
cd web/backend
.venv/bin/python -m pytest
```

## Frontend quickstart

```bash
cd web/frontend
npm install
npm run dev
```

The Vite dev server proxies `/api` to `http://localhost:8000`, so the backend
must be running. To use a remote API instead, set `VITE_API_URL`
(e.g. `VITE_API_URL=https://example.com/api/v1 npm run dev`).

Create a production build with `npm run build` (typecheck + Vite bundle).

## API overview

All endpoints are under `/api/v1` and accept/return JSON.

| Endpoint | Purpose |
|---|---|
| `POST /ciphers/caesar` | Caesar encrypt/decrypt with key 0–25 |
| `POST /ciphers/caesar/crack` | Try all 26 keys, ranked by chi-squared score against English frequencies |
| `POST /ciphers/affine` | Affine encrypt/decrypt, validates `gcd(a, 26) = 1` |
| `POST /ciphers/hill` | Hill cipher with a 2×2 matrix, validates invertibility mod 26 |
| `POST /rsa/generate` | Generate an RSA key pair (2048/3072/4096) |
| `POST /rsa/encrypt` | RSA-OAEP-SHA256 encrypt with a PEM public key |
| `POST /rsa/decrypt` | RSA-OAEP-SHA256 decrypt with a PEM private key |
| `POST /utilities/digest` | MD5 / SHA-256 / SHA-512 hexadecimal digest |
| `POST /utilities/base64` | Base64 encode/decode of UTF-8 text |

## Security notes

- The API is stateless: RSA private keys are returned once and never stored.
  They must not be committed (see `.gitignore`: `*.prive`, `*_private.pem`).
- Classical ciphers (Caesar, Affine, Hill) are broken by design and are for
  education only. MD5 is included for demonstration and is flagged as weak.
- CORS origins for the frontend dev server are configured through the
  `CORS_ORIGINS` environment variable (comma-separated list).
