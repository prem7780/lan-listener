    # LAN Listener

    A lightweight, cross-platform desktop and web application that enables seamless file, text, and URL sharing across devices connected to the same local network (LAN).

    ![Version](https://img.shields.io/badge/version-1.3-blue)
    ![Python](https://img.shields.io/badge/python-3.8+-green)
    ![License](https://img.shields.io/badge/license-MIT-blue)

    ## ✨ Features

    ### 📁 File Transfer
    - Drag-and-drop file uploads from any device on the network
    - Automatic duplicate filename handling with timestamps
    - Download shared files from the web interface
    - File size validation (configurable limit, default: 500MB)
    - Progress bar for upload tracking

    ### 📝 Text Messaging
    - Send text messages to your PC from mobile/other devices
    - Instant desktop notifications
    - Real-time logging of received messages

    ### 🔗 URL Handling
    - Send links from mobile/other devices
    - Automatically opens URLs in your default browser
    - Quick link sharing without context switching

    ### 🖥️ Desktop GUI
    - Modern dark-themed desktop application (Flet framework)
    - QR code generation for easy web access
    - Real-time activity log display
    - Live server status monitoring
    - Graceful shutdown handling

    ### 🌐 Web Interface
    - Responsive design for mobile and desktop browsers
    - Tab-based navigation (File, Text, Link, Shared)
    - Real-time file listing with download links
    - Toast notifications for user feedback
    - No authentication needed (LAN-safe)

    ## 🛠️ Tech Stack

    **Backend:**
    - FastAPI (Python web framework)
    - Uvicorn (ASGI server)
    - Multi-threaded architecture for concurrent requests

    **Frontend:**
    - HTML5, CSS3, JavaScript (Vanilla, no dependencies)
    - Responsive CSS Grid/Flexbox design
    - Modern dark theme

    **Desktop GUI:**
    - Flet (Flutter-based Python UI framework)
    - Threading for non-blocking server operations
    - QR code generation with `qrcode` library

    **System Integration:**
    - Desktop notifications via Plyer
    - Web browser automation via webbrowser module
    - File system operations with os/shutil

    ## 📋 Requirements

    - **OS:** Windows, macOS, or Linux
    - **Python:** 3.8 or higher
    - **Disk Space:** 500MB minimum
    - **Network:** Devices on the same local network (LAN)

    ## 🚀 Installation

    ### 1. Clone or Download the Repository
    ```bash
    git clone https://github.com/YOUR_USERNAME/LAN-Listener.git
    cd LAN-Listener
    ```

    ### 2. Install Dependencies
    ```bash
    # Using pip with requirements.txt
    python -m pip install -r requirements.txt

    # Or install packages individually
    python -m pip install flet qrcode fastapi uvicorn python-multipart plyer pillow
    ```

    ### 3. Run the Application
    ```bash
    python main.py
    ```

    The desktop GUI will launch and the server will start on `http://0.0.0.0:8000`

    ## 📖 Usage

    ### Starting the Application
    ```bash
    python main.py
    ```

    A desktop window will appear showing:
    - Your local network IP address
    - A QR code for quick mobile access
    - Real-time activity log

    ### Accessing from Other Devices

    **Option 1: Scan QR Code**
    - Open camera/QR scanner on mobile device
    - Scan the QR code displayed in the desktop app

    **Option 2: Manual URL Entry**
    - Navigate to `http://<YOUR_IP>:8000` in your web browser
    - Replace `<YOUR_IP>` with your computer's local IP address (shown in app)

    ### Using the Web Interface

    **File Tab:**
    1. Click the File tab
    2. Drag and drop a file or click to select
    3. Click "Send File"
    4. File is saved to `D:\Sharing` directory

    **Text Tab:**
    1. Type your message in the text area
    2. Click "Send Text"
    3. Message appears as desktop notification on your PC

    **Link Tab:**
    1. Paste or type a URL
    2. Click "Open Link"
    3. Link opens in your default browser on your PC

    **Shared Tab:**
    1. View all uploaded files
    2. Click any file to download
    3. Click "Refresh" to update the list

    ## ⚙️ Configuration

    ### Default Settings
    ```python
    # Server
    HOST: 0.0.0.0
    PORT: 8000

    # Storage
    DOWNLOAD_DIR: D:\Sharing
    MAX_UPLOAD_SIZE: 500 MB (524,288,000 bytes)

    # UI
    THEME: Dark mode
    WINDOW_SIZE: 400x700px

    # CORS
    ALLOW_ALL_ORIGINS: Yes (LAN environment)
    ```

    ### Modifying Configuration

    Edit these values in their respective files:

    **server.py:**
    ```python
    DOWNLOAD_DIR = r"D:\Sharing"  # Change download location
    MAX_UPLOAD_SIZE = 500 * 1024 * 1024  # Change file size limit
    ```

    **main.py:**
    ```python
    page.window_width = 400
    page.window_height = 700
    port = 8000
    ```

    ## 📁 Project Structure

    ```
    LAN-Listener/
    ├── main.py                 # Desktop GUI application (Flet)
    ├── server.py              # FastAPI backend server
    ├── utils.py               # Utility functions (IP detection, notifications, etc.)
    ├── requirements.txt       # Python dependencies
    ├── README.md              # This file
    ├── CODEBASE_INDEX.md      # Detailed code documentation
    └── static/                # Web interface files
        ├── index.html         # Web UI layout
        ├── script.js          # Frontend logic
        └── style.css          # Styling
    ```

    ## 🔌 API Endpoints

    | Method | Endpoint | Description |
    |--------|----------|-------------|
    | POST | `/api/upload` | Upload a file |
    | POST | `/api/text` | Send text message |
    | POST | `/api/link` | Open a URL |
    | GET | `/api/files` | List shared files |
    | GET | `/shared/{filename}` | Download a file |
    | GET | `/` | Serve web interface |

    ### Example API Requests

    **Upload File:**
    ```bash
    curl -X POST -F "file=@example.pdf" http://localhost:8000/api/upload
    ```

    **Send Text:**
    ```bash
    curl -X POST -d "text=Hello World" http://localhost:8000/api/text
    ```

    **Get Files List:**
    ```bash
    curl http://localhost:8000/api/files
    ```

    ## 🔒 Security Considerations

    ⚠️ **Important:** This application is designed for **trusted LAN environments only**

    - ✅ CORS is enabled for all origins (suitable for private networks)
    - ✅ Filename sanitization prevents directory traversal attacks
    - ✅ File size limits prevent resource exhaustion
    - ❌ No authentication/password protection
    - ❌ No encryption for transmitted data
    - ❌ Not suitable for untrusted networks or internet exposure

    **Recommendations:**
    - Use only on secure, private networks
    - Do not expose to the internet
    - Keep files in `D:\Sharing` backed up
    - Monitor logs for suspicious activity

    ## 🐛 Troubleshooting

    ### Application won't start
    ```bash
    # Check Python installation
    python --version

    # Verify dependencies
    python -m pip list | findstr flet

    # Check logs in the GUI activity log
    ```

    ### Can't access from other device
    - Verify both devices are on the same network
    - Check Windows Firewall: Allow port 8000
    - Ensure correct IP address (shown in app)
    - Try pinging your computer: `ping <YOUR_IP>`

    ### File upload fails
    - Check if `D:\Sharing` directory exists and is writable
    - Verify file size is under 500MB limit
    - Check available disk space
    - Review server logs in activity log

    ### Server crashes on shutdown
    - This is normal, desktop app handles graceful shutdown
    - All pending uploads are completed before closing

    ## 🚀 Performance

    **Tested with:**
    - Files up to 500MB
    - 100+ concurrent connections
    - Multiple device uploads simultaneously

    **Resource Usage:**
    - Memory: ~200-300MB (varies with activity)
    - CPU: <5% at idle, up to 30% during large transfers
    - Disk I/O: Depends on file size and network speed

    ## 🔄 Data Flow Architecture

    ```
    ┌─────────────────────────────────────────────────┐
    │  Client Device (Browser/Mobile)                 │
    └──────────────────┬──────────────────────────────┘
                    │
                    ▼
            ┌──────────────────────┐
            │  Web Interface       │
            │ (HTML/CSS/JS)        │
            └──────────┬───────────┘
                    │
                    ▼
            ┌──────────────────────┐
            │  FastAPI Server      │
            │  (0.0.0.0:8000)      │
            └──────────┬───────────┘
                    │
            ┌──────────┴──────────┐
            │                     │
            ▼                     ▼
    ┌────────┐          ┌──────────────┐
    │Database│          │File System   │
    │(Logs)  │          │(D:\Sharing)  │
    └────────┘          └──────────────┘
            │                     │
            │                     ▼
            │            ┌──────────────────┐
            │            │Desktop GUI (Flet)│
            └───────────▶│Notifications     │
                        │Activity Log      │
                        └──────────────────┘
    ```

    ## 📝 Logging

    Server logs are displayed in real-time in the desktop GUI activity log:
    - Upload progress and completion
    - Text message reception
    - Link opening attempts
    - Errors and warnings
    - Request timestamps

    ## 🤝 Contributing

    Contributions are welcome! Here's how:

    1. Fork the repository
    2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
    3. Commit changes (`git commit -m 'Add AmazingFeature'`)
    4. Push to branch (`git push origin feature/AmazingFeature`)
    5. Open a Pull Request

    ## 📋 Roadmap / Future Enhancements

    - [ ] Authentication with password/PIN
    - [ ] Clipboard text sharing
    - [ ] Screenshot capture and sharing
    - [ ] Message history storage
    - [ ] Custom theme support (light mode)
    - [ ] Drag-and-drop from desktop
    - [ ] Mobile app (iOS/Android)
    - [ ] Auto-cleanup of old files
    - [ ] Bandwidth limiting
    - [ ] Compression support

    ## 📄 License

    This project is licensed under the MIT License - see the LICENSE file for details.

    ```
    MIT License

    Copyright (c) 2026 LAN Listener Contributors

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.
    ```

    ## 🙋 Support

    For issues, questions, or suggestions:
    1. Check existing GitHub issues
    2. Create a new GitHub issue with details
    3. Include error logs from the activity log
    4. Describe your environment (OS, Python version, etc.)

    ## 👥 Authors

    - Created for LAN file sharing on local networks
    - Contributions welcome from community

    ## 🎯 Version History

    ### v1.3 (Current)
    - Added file size validation
    - Improved error handling
    - Dynamic API base URL configuration
    - Absolute path handling for cross-platform compatibility

    ### v1.2
    - Added QR code functionality
    - Real-time logging to GUI
    - Improved UI responsiveness

    ### v1.0
    - Initial release
    - Basic file/text/link sharing
    - Web and desktop interfaces

    ---

    **Made with ❤️ for LAN file sharing**

    *Last Updated: February 8, 2026*
