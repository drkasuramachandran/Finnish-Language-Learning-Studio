
# Deployment guide

## 1. GitHub
Create a repository such as `finnish-language-studio`. Extract the project ZIP and push the complete folder to the repository.

## 2. Deploy the backend on Render
1. Create a new **Web Service** and connect the GitHub repository.
2. Set **Root Directory** to `backend`.
3. Runtime: Python.
4. Build command: `pip install -r requirements.txt`
5. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Add environment variable `CORS_ORIGINS` with your Vercel frontend URL, for example `https://your-finnish-app.vercel.app`.
7. For persistent progress data, attach a Render persistent disk and set `DATABASE_PATH` to a file path on that disk. SQLite is suitable for a single-instance personal deployment, not a horizontally scaled multi-user service.

## 3. Deploy the frontend on Vercel
1. Import the same GitHub repository into Vercel.
2. Set Root Directory to `frontend`.
3. Framework preset: Vite.
4. Build command: `npm run build`.
5. Output directory: `dist`.
6. Add environment variable `VITE_API_URL` = your Render backend URL (without a trailing slash).
7. Deploy, then add the Vercel URL to backend `CORS_ORIGINS`.

## 4. Custom domain
Add your chosen subdomain in Vercel project settings and create the DNS record requested by Vercel at your DNS provider. Do not change existing website DNS records unless you intend to move that domain.

## Production upgrades recommended
- Replace SQLite with managed PostgreSQL for multiple learners.
- Add user accounts and secure authentication before storing personal learner profiles.
- Add reviewed lesson content and licensed native-speaker recordings.
- Add automated tests, rate limiting, monitoring and backups.
- Configure a privacy policy before collecting learner analytics.
