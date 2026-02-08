
import socket
import webbrowser
from plyer import notification
import platform
import logging

logger = logging.getLogger("lan_listener")

def get_local_ip():
    """
    Robustly attempts to find the local LAN IP address.
    Connects to a public DNS server (8.8.8.8) to determine the interface used for internet access.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # doesn't even have to be reachable
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def show_notification(title, message):
    """
    Shows a desktop notification.
    """
    try:
        notification.notify(
            title=title,
            message=message,
            app_name='LAN Listener',
            # app_icon='path/to/icon.ico',  # TODO: Add icon later if needed
            timeout=10,
        )
    except Exception as e:
        logger.error(f"Error showing notification: {e}")

def open_url(url):
    """
    Opens a URL in the default web browser.
    """
    try:
        webbrowser.open(url)
        return True
    except Exception as e:
        logger.error(f"Error opening URL: {e}")
        return False
