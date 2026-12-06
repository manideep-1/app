# Backend setup (local)

If **all API calls fail** or the backend won’t start, check the following.

## 1. Environment file

The backend needs `backend/.env` with at least:

- **MONGO_URL** – MongoDB connection string (e.g. `mongodb://localhost:27017`)
- **DB_NAME** – Database name (e.g. `ifelse_db`)

If `backend/.env` is missing (e.g. after a fresh clone):

```bash
cd backend
cp .env.example .env
# Edit .env and set MONGO_URL and DB_NAME (and JWT_SECRET for production)
```

## 2. MongoDB running

The backend uses MongoDB. Start it before starting the API:

- **macOS (Homebrew):** `brew services start mongodb-community` or run `mongod`
- **Docker:** `docker run -d -p 27017:27017 mongo:latest`
- **Linux:** `sudo systemctl start mongod` (or equivalent)

Check that MongoDB is up:

```bash
# Optional: test connection
mongosh mongodb://localhost:27017 --eval "db.runCommand({ ping: 1 })"
```

## 3. Start the backend

```bash
cd backend
pip install -r requirements.txt   # or use a venv
uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

## 4. Verify

- **Health:** Open or curl `http://127.0.0.1:8000/api/health`
  - `200` and `{"status": "healthy"}` → backend and DB are OK
  - `503` and `"Database not configured"` → add/fix `backend/.env` (MONGO_URL, DB_NAME)
  - `503` and `"MongoDB unreachable"` → start MongoDB
- **Docs:** `http://127.0.0.1:8000/docs`

## 5. Seed data (optional)

To load problems and create the demo user:

```bash
cd backend
python seed_db.py
```

Demo login: **demo@ifelse.com** / **demo123**
