# Hosting

The frontend is a static build (Vercel works, see `vercel-deployment.md`). The backend needs a Linux
server (VM) with Docker, because every submission runs in its own short-lived container. Serverless
hosts cannot run it.

## Server setup

1. Install Docker with the compose plugin, clone the repository, and create a `.env` file next to
   `docker-compose.yml` (never commit it):

   ```
   JWT_SECRET=<private random value, 32+ characters>
   CORS_ORIGINS=https://your-frontend.example.com
   ADMIN_EMAIL=you@example.com
   ADMIN_PASSWORD=<12+ characters>
   SMTP_HOST=...
   SMTP_PORT=587
   SMTP_USER=...
   SMTP_PASSWORD=...
   MAIL_FROM=...
   OPENAI_API_KEY=...        # optional, AI Coach
   GOOGLE_CLIENT_ID=...      # optional, Google Sign-In
   ENABLE_DEMO_ACCOUNT=true  # optional, shared demo login
   ```

   Generate the secret with `python -c "import secrets; print(secrets.token_urlsafe(48))"`.

2. Start everything: `docker compose up -d --build`. This builds the eight runner images too.

3. Load the problem set: `./scripts/restore-problems.sh mongodb://localhost:27017`.
   The archive in `db_export/` is produced on a development machine by `./scripts/export-problems.sh`.
   Use it instead of re-seeding: it carries the reviewed test cases, starters and drivers.

4. Put a reverse proxy with HTTPS (Caddy, nginx) in front of port 8000 and point
   `REACT_APP_BACKEND_URL` of the frontend build at that address.

## What `APP_ENV=production` does

The compose file sets it by default. With it the backend:

- refuses to start unless `JWT_SECRET` is a private value of at least 32 characters;
- never creates the default admin account, and locks it if a copied database still has it with the
  default password. The admin comes from `ADMIN_EMAIL` / `ADMIN_PASSWORD`;
- never runs submitted code outside a container (the local Python/Node fallback is development only);
- never returns the signup code in the API response. Without SMTP settings, signup is unavailable;
- closes `/auth/register`, which creates accounts without verifying the email. Signup goes through
  the emailed code or Google.

## Demo login

The "Try demo" button uses a shared, non-admin account with a public password. It is off in
production. To offer it, set `ENABLE_DEMO_ACCOUNT=true` for the backend and build the frontend with
`REACT_APP_SHOW_DEMO_LOGIN=true`. Its password cannot be changed through the app.

## Ports

`BACKEND_PORT` (default 8000) and `MONGO_PORT` (default 27017) change the host ports in
`docker-compose.yml`, for a machine where those are taken.

## Things to know

- MongoDB has no password and is published on `127.0.0.1` only. Keep it that way, or add
  authentication before exposing it.
- The backend container mounts the Docker socket to start runner containers, which gives it control
  of the host's Docker. Use a server dedicated to this app.
- Run a single backend process: rate limits and the execution queue are kept in memory.
  `MAX_CONCURRENT_EXECUTIONS` (default 4) caps parallel runner containers; each may use 256 MB.
