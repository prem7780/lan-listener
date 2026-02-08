# LAN Listener - Codebase Index

## Project Overview
**LAN Listener v1.3** is a cross-platform desktop and web application that enables users to send files, text, and links to their PC over a local network (LAN).

---

## 📁 Project Structure

```
LAN Listener(python)/
├── Source Code/
│   ├── main.py              # GUI application entry point
│   ├── server.py            # FastAPI backend server
│   ├── utils.py             # Utility functions
│   └── static/              # Frontend assets
│       ├── index.html       # Web UI layout
│       ├── script.js        # Frontend logic
│       └── style.css        # Frontend styling
├── __pycache__/             # Python cache
└── CODEBASE_INDEX.md        # This file
```

---

## 📄 File Reference

### [main.py](main.py)
**Purpose:** Desktop GUI application using Flet framework

**Key Components:**
- **GuiLogHandler Class**: Custom logging handler that displays logs in the GUI
  - `__init__(list_view, page)`: Initialize handler with UI elements
  - `emit(record)`: Display log messages in ListView, maintain 100-message limit

- **main(page: ft.Page) Function**: Main application entry point
  - **Features:**
    - Dark-themed desktop window (400x700px)
    - QR code generation for server URL
    - IP and port configuration (default: 8000)
    - Graceful server shutdown on window close
    - Real-time log display from multiple loggers
  
- **Logging Setup:**
  - Monitors: `uvicorn.error`, `uvicorn.access`, `lan_listener`
  - Formats timestamps as HH:MM:SS
  - GUI updates on main thread for thread safety

- **Imports:**
  ```python
  flet, threading, qrcode, base64, logging, time, server, utils
  ```

---

### [server.py](server.py)
**Purpose:** FastAPI backend server for handling client requests

**Key Configuration:**
- **Base Download Directory:** `D:\Sharing`
- **CORS:** Enabled for all origins (LAN environment)
- **Port:** 8000 (referenced from main.py)

**API Endpoints:**

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/upload` | Receive and save files |
| POST | `/api/text` | Receive text messages |
| POST | `/api/link` | Receive and open URLs |
| GET | `/api/files` | List files in shared directory |

**Detailed Endpoints:**

1. **POST /api/upload**
   - Accepts file uploads via multipart form data
   - Sanitizes filenames using `os.path.basename()`
   - Handles duplicate filenames by appending timestamp
   - Saves to: `D:\Sharing\{filename}`
   - Returns: `{"info": "file '{filename}' saved"}`
   - Shows desktop notification on success
   - Error handling: HTTP 500 on failure

2. **POST /api/text**
   - Accepts text via form data
   - Logs and displays notification
   - Returns: `{"status": "ok", "message": text}`

3. **POST /api/link**
   - Accepts URL via form data
   - Opens in default web browser
   - Returns: `{"status": "ok", "url": url}`
   - HTTP 500 if URL fails to open

4. **GET /api/files**
   - Lists all files in `D:\Sharing`
   - Returns: `{"files": [...]}`
   - Includes error field on failure

**Static File Mounts:**
- `/shared`: Maps to download directory (`D:\Sharing`)
- `/`: Maps to `static/` directory for frontend

---

### [utils.py](utils.py)
**Purpose:** Shared utility functions

**Functions:**

1. **get_local_ip()** → `str`
   - Robustly detects local LAN IP address
   - Method: Connects to Google DNS (8.8.8.8) on port 1 without sending data
   - Fallback: Returns `127.0.0.1` if detection fails
   - Used by: main.py for QR code generation

2. **show_notification(title: str, message: str)** → `None`
   - Displays desktop notification
   - Parameters:
     - `title`: Notification title
     - `message`: Notification message
     - `timeout`: 10 seconds
   - Uses: `plyer.notification` library
   - Cross-platform compatible

3. **open_url(url: str)** → `bool`
   - Opens URL in default web browser
   - Returns: `True` on success, `False` on failure
   - Uses: `webbrowser` module
   - Error logging via `lan_listener` logger

---

### [static/index.html](static/index.html)
**Purpose:** Web interface layout

**Structure:**
- Header: Title "LAN Listener v1.3" and tagline
- Tab Navigation: 4 tabs for different functions
- Sections:
  1. **File Tab** - Drag & drop file upload
  2. **Text Tab** - Text message input
  3. **Link Tab** - URL input
  4. **Shared Tab** - View downloaded files

**Key Elements:**
- Drop zone for file drag-and-drop
- Progress bar for uploads
- Tab switching functionality
- Toast notifications
- File list display

---

### [static/script.js](static/script.js)
**Purpose:** Frontend application logic (190 lines)

**Key Functions:**

1. **showTab(tabId: string)**
   - Switches between tabs
   - Hides/shows content sections
   - Updates active button styling
   - Auto-loads file list when switching to shared tab

2. **showToast(message: string)**
   - Displays temporary notification (3 seconds)
   - Updates toast element visibility

3. **sendText()**
   - Retrieves text from textarea
   - POSTs to `/api/text`
   - Clears input on success
   - Shows toast feedback

4. **Additional Functions** (not fully shown):
   - File upload handling
   - Link handling
   - File listing (`loadFiles()`)
   - Drag-and-drop support

---

### [static/style.css](static/style.css)
**Purpose:** Frontend styling (not fully indexed)

**Features:**
- Dark theme styling
- Card-based layout
- Tab navigation styles
- Responsive design
- Progress bar styling
- Toast notification styles

---

## 🔄 Data Flow

```
User (Browser/Desktop)
    ↓
Frontend (index.html + script.js)
    ↓
API Endpoints (server.py)
    ↓
Business Logic (utils.py)
    ↓
System (Files, Notifications, Browser)
    ↓
Desktop GUI (main.py - via logging)
```

---

## 🔧 Dependencies

**Backend:**
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `python-multipart` - File upload handling

**Frontend:**
- HTML5, CSS3, JavaScript (vanilla)

**Desktop GUI:**
- `flet` - Flutter-based GUI framework
- `qrcode` - QR code generation
- `plyer` - Cross-platform notifications
- `logging` - Built-in logging

**Utilities:**
- `socket` - IP detection
- `webbrowser` - URL opening
- `shutil` - File operations
- `os`, `datetime` - System operations

---

## 🎯 Key Features

1. **File Transfer** - Drag-and-drop file upload to `D:\Sharing`
2. **Text Messaging** - Send text messages that appear as notifications
3. **URL Opening** - Send links to automatically open in browser
4. **File Listing** - View downloaded files from any device
5. **QR Code Access** - Desktop app generates QR code for easy web access
6. **Real-time Logging** - GUI displays server logs live
7. **Cross-platform** - Works on Windows, Linux, macOS
8. **CORS Enabled** - Accessible from any device on LAN

---

## 🔐 Security Notes

- CORS allows all origins (suitable for private LAN only)
- Filename sanitization prevents directory traversal
- No authentication (assumes trusted LAN environment)

---

## 📊 Version
- Current: v1.3
- Status: Active Development

---

*Index Generated: February 8, 2026*
