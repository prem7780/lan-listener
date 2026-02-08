
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import shutil
from datetime import datetime
import logging
from pathlib import Path
from utils import show_notification, open_url

# Logging Setup
logger = logging.getLogger("lan_listener") # Use dedicated app logger

# Configuration
DOWNLOAD_DIR = r"D:\Sharing"
MAX_UPLOAD_SIZE = 500 * 1024 * 1024  # 500 MB limit
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Get absolute path for static files
STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI()

# Enable CORS (allow all for LAN)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/upload")
def upload_file(file: UploadFile = File(...)):
    try:
        # Ensure download directory exists (just in case)
        os.makedirs(DOWNLOAD_DIR, exist_ok=True)

        # Check file size before processing
        file.file.seek(0, 2)  # Seek to end
        file_size = file.file.tell()
        file.file.seek(0)  # Reset to start
        
        if file_size > MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=413, detail=f"File too large. Max size: {MAX_UPLOAD_SIZE // (1024*1024)} MB")

        # Sanitize filename
        original_filename = file.filename if file.filename else "unknown_file"
        safe_filename = os.path.basename(original_filename)
        
        file_location = os.path.join(DOWNLOAD_DIR, safe_filename)
        
        # Handle duplicate filenames
        if os.path.exists(file_location):
            base, ext = os.path.splitext(safe_filename)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_location = os.path.join(DOWNLOAD_DIR, f"{base}_{timestamp}{ext}")

        # Write file
        logger.info(f"Starting upload: {safe_filename} to {file_location}")
        try:
            with open(file_location, "wb") as file_object:
                shutil.copyfileobj(file.file, file_object)
        except Exception as io_err:
             logger.error(f"IO Error writing file: {io_err}")
             raise io_err
        
        msg = f"File saved: {safe_filename}"
        logger.info(msg)
        show_notification("File Received", msg)
        return {"info": f"file '{original_filename}' saved"}
    except Exception as e:
        logger.error(f"Error saving file: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.post("/api/text")
async def receive_text(text: str = Form(...)):
    msg = f"Text received: {text}"
    logger.info(msg)
    show_notification("Text Received", text)
    return {"status": "ok", "message": text}

@app.post("/api/link")
async def open_link(url: str = Form(...)):
    msg = f"Link received: {url}"
    logger.info(msg)
    if open_url(url):
        show_notification("Link Opened", url)
        return {"status": "ok", "url": url}
    else:
        logger.error(f"Failed to open link: {url}")
        raise HTTPException(status_code=500, detail="Failed to open link")

@app.get("/api/files")
def list_files():
    try:
        files = []
        if os.path.exists(DOWNLOAD_DIR):
            files = [f for f in os.listdir(DOWNLOAD_DIR) if os.path.isfile(os.path.join(DOWNLOAD_DIR, f))]
        return {"files": files}
    except Exception as e:
        logger.error(f"Error listing files: {e}")
        return {"files": [], "error": str(e)}

# Serve shared files
app.mount("/shared", StaticFiles(directory=DOWNLOAD_DIR), name="shared")

# Serve static files (Frontend) - must be last to not shadow API routes
app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")


# Global server instance
server_instance = None

def start_server(host: str, port: int):
    global server_instance
    config = uvicorn.Config(app, host=host, port=port, log_level="info", log_config=None)
    server_instance = uvicorn.Server(config)
    server_instance.run()

def stop_server():
    global server_instance
    if server_instance:
        server_instance.should_exit = True

if __name__ == "__main__":
    # Configure logging for standalone testing
    logging.basicConfig(level=logging.INFO)
    start_server("0.0.0.0", 8000)
