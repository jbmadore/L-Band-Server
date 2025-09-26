from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
import psutil, datetime, json, subprocess, time, os

from app.measure import follow_bandl_file, parse_bandl_file

app = FastAPI()

# --- Variables globales ---
fake_process = None
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "..", "POLRA3_FAKE.dat")

# --- Frontend ---
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

# --- Stats ---
@app.get("/stats")
def get_stats():
    return {
        "time": datetime.datetime.now().isoformat(),
        "cpu_percent": psutil.cpu_percent(),
        "mem": psutil.virtual_memory().percent
    }

@app.get("/stats/stream")
def stream_stats():
    def event_generator():
        while True:
            snapshot = {
                "time_pi": datetime.datetime.now().isoformat(),
                "cpu_percent": psutil.cpu_percent(),
                "mem": psutil.virtual_memory().percent
            }
            yield f"data: {json.dumps(snapshot)}\n\n"
            time.sleep(2)  # toutes les 2 secondes
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# --- Time (test mode, no real system update) ---
@app.post("/time/set")
async def set_clock(request: Request):
    body = await request.json()
    iso_time = body.get("iso_time")
    if not iso_time:
        return {"status": "error", "msg": "iso_time missing"}
    return {"status": "ok", "received_time": iso_time}

# --- Data preview ---
@app.get("/measure")
def preview_measure():
    result = parse_bandl_file(DATA_FILE)
    return result["data"].head(10).to_dict(orient="records")

# --- Stream mesures (SSE) ---
@app.get("/stream")
def stream_measure():
    def event_generator():
        for row in follow_bandl_file(DATA_FILE):
            yield f"data: {json.dumps(row)}\n\n"
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# --- Fake control ---
@app.post("/fake/start")
def start_fake():
    global fake_process

    # si déjà en cours
    if fake_process is not None and fake_process.poll() is None:
        return {"status": "already running"}

    # supprimer ancien fichier pour recommencer à zéro
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)

    # lancer le fake generator
    fake_process = subprocess.Popen(
        ["python", "scripts/fake_bandl.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return {"status": "started", "pid": fake_process.pid}

@app.post("/fake/stop")
def stop_fake():
    global fake_process
    if fake_process is None or fake_process.poll() is not None:
        return {"status": "not running"}
    fake_process.terminate()
    try:
        fake_process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        fake_process.kill()
    return {"status": "stopped"}
