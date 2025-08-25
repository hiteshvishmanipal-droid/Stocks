"""
Chrome UI Launcher for Stock Price Predictor
Simple launcher that starts the Flask app and opens Chrome
"""

import subprocess
import webbrowser
import time
import threading
import sys
import os

def start_flask_app():
    """Start the Flask application."""
    try:
        # Start the Chrome UI Flask app
        subprocess.run([sys.executable, "chrome_ui.py"], cwd=os.getcwd())
    except Exception as e:
        print(f"Error starting Flask app: {e}")

def open_chrome_browser():
    """Open Chrome browser after Flask starts."""
    print("⏳ Waiting for Flask to start...")
    time.sleep(3)  # Wait for Flask to start
    
    print("🌐 Opening Chrome browser...")
    try:
        # Try to open Chrome specifically
        if os.name == 'nt':  # Windows
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
            ]
            
            chrome_found = False
            for chrome_path in chrome_paths:
                if os.path.exists(chrome_path):
                    subprocess.Popen([chrome_path, "http://localhost:5000"])
                    chrome_found = True
                    break
            
            if not chrome_found:
                webbrowser.open("http://localhost:5000")
        else:
            webbrowser.open("http://localhost:5000")
            
        print("✅ Chrome browser opened!")
        print("📱 Navigate to: http://localhost:5000")
        
    except Exception as e:
        print(f"Could not open Chrome automatically: {e}")
        print("📱 Please open your browser and go to: http://localhost:5000")

def main():
    """Main launcher function."""
    print("🚀 Stock Price Predictor - Chrome UI Launcher")
    print("=" * 50)
    print("🌐 Starting Flask web server...")
    print("📱 Chrome will open automatically!")
    print("🔍 Analyze BSE, NSE, and US stocks")
    print("=" * 50)
    
    # Start browser opening in a separate thread
    browser_thread = threading.Thread(target=open_chrome_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Start Flask app (this will block)
    start_flask_app()

if __name__ == "__main__":
    main()
