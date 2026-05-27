# Jet Fighter

Jet Fighter is a browser-based airplane shooter game served by FastAPI.
The game frontend lives in `static/index.html`, and the backend server is in `server.py`.

## Features

- Play a canvas shooter game in the browser
- WASD movement and shooting
- Enemy waves, bullets, scoring, and health
- Powerups and temporary player revive behavior
- Responsive layout for different screen sizes

## Run locally

1. Open a terminal in `Jet Fighter/`
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Start the server:
   ```powershell
   cd "C:\Users\user\VS PROJECTS\Jet Fighter"
   python -m uvicorn server:app --reload --host 127.0.0.1 --port 8000
   ```
4. Open the game in your browser:
   ```text
   http://127.0.0.1:8000/
   ```

## API endpoints

- `/` serves the game HTML
- `/static/` serves static assets
- `/api` returns a simple JSON game status response

## Notes

- If the server is already running, stop it with `Ctrl+C` before restarting.
- Use the `server.py` module name in the `uvicorn` command.
