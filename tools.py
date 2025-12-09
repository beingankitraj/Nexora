import datetime
import webbrowser
import platform
import os

def get_system_time():
    """Returns the current system time."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_os_info():
    """Returns operating system information."""
    return f"{platform.system()} {platform.release()}"

def open_website(url):
    """Opens a website in the default browser."""
    if not url.startswith('http'):
        url = 'https://' + url
    try:
        webbrowser.open(url)
        return f"Opening {url}..."
    except Exception as e:
        return f"Failed to open {url}: {str(e)}"

def execute_tool(tool_name, **kwargs):
    """Executes a tool by name."""
    if tool_name == "get_time":
        return get_system_time()
    elif tool_name == "get_os_info":
        return get_os_info()
    elif tool_name == "open_website":
        return open_website(kwargs.get("url", ""))
    else:
        return "Unknown tool."
