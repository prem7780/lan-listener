
import flet as ft
import threading
import qrcode
import io
import base64
import logging
import time # Added for sleep
from server import start_server, stop_server # Import stop_server
from utils import get_local_ip

# Custom Logging Handler
class GuiLogHandler(logging.Handler):
    def __init__(self, list_view, page):
        super().__init__()
        self.list_view = list_view
        self.page = page

    def emit(self, record):
        try:
            msg = self.format(record)
            # Schedule UI update on main thread
            self.list_view.controls.insert(0, ft.Text(f"> {msg}", font_family="Consolas"))
            if len(self.list_view.controls) > 100:
                self.list_view.controls.pop()
            self.page.update()
        except Exception as e:
            # Silently fail to avoid crashing the GUI
            print(f"Error in GuiLogHandler: {e}")

def main(page: ft.Page):
    page.title = "LAN Listener"
    page.theme_mode = "dark"
    page.window_width = 400
    page.window_height = 700
    page.padding = 20
    
    # Handle Window Close
    def window_event(e):
        if e.data == "close":
            page.title = "Stopping Server..."
            page.update()
            stop_server()
            # Give server a moment to shutdown sockets
            time.sleep(0.5) 
            page.window_destroy()

    page.window_prevent_close = True
    page.on_window_event = window_event

    # ... (Rest of UI setup) ...

    # Get Local IP
    local_ip = get_local_ip()
    port = 8000
    url = f"http://{local_ip}:{port}"
    
    # Generate QR Code
    qr = qrcode.QRCode(box_size=10, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_base64 = base64.b64encode(img_byte_arr.getvalue()).decode('utf-8')
    img_src = f"data:image/png;base64,{img_base64}"

    # UI Components
    qr_image = ft.Image(
        src=img_src,
        width=250,
        height=250,
        fit="contain"
    )

    ip_text = ft.Text(url, size=20, weight="bold", color="blue200")
    status_text = ft.Text("Server Running...", color="green400")

    log_list = ft.ListView(expand=True, spacing=5, padding=10, auto_scroll=False)
    
    log_container = ft.Container(
        content=log_list,
        border=ft.Border.all(1, "grey"),
        border_radius=10,
        padding=10,
        expand=True,
    )

    # Setup Logging to GUI
    # We grab the 'uvicorn' logger and attach our handler
    # We also grab 'uvicorn.access' for request logs
    gui_handler = GuiLogHandler(log_list, page)
    formatter = logging.Formatter('%(asctime)s - %(message)s', datefmt='%H:%M:%S')
    gui_handler.setFormatter(formatter)

    # Configure multiple loggers to feed into the GUI
    # Configure multiple loggers to feed into the GUI
    # Removed "uvicorn" because attaching to it AND its children (error/access) causes duplicates
    loggers = ["uvicorn.error", "uvicorn.access", "lan_listener"]
    for logger_name in loggers:
        l = logging.getLogger(logger_name)
        l.setLevel(logging.INFO)
        l.addHandler(gui_handler)
        l.propagate = False # Prevent bubbling up to avoid duplicates if root logger has handlers

    # Layout
    page.add(
        ft.Column(
            [
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("Scan to Connect", size=16),
                            qr_image,
                            ip_text,
                            status_text,
                        ],
                        horizontal_alignment="center",
                         spacing=10
                    ),
                    alignment=ft.Alignment(0, 0),
                    padding=10
                ),
                ft.Divider(),
                ft.Text("Activity Log", size=16),
                log_container,
            ],
            expand=True,
            horizontal_alignment="center"
        )
    )

    # Start Server in Thread
    server_thread = threading.Thread(
        target=start_server,
        args=("0.0.0.0", port),
        daemon=True
    )
    server_thread.start()
    
    page.update()

if __name__ == "__main__":
    ft.app(main)
