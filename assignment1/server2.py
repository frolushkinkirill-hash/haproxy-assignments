import http.server
import socketserver

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        html = """
        <html>
            <body style="background: #f8e8e8; padding: 40px;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; background: white; border-radius: 10px;">
                    <h1 style="color: #e74c3c;">Python Server 2</h1>
                    <p><strong>Port:</strong> 8002</p>
                    <p><strong>Load Balancer:</strong> HAProxy L4</p>
                    <p>This is response from <strong>Server 2</strong></p>
                </div>
            </body>
        </html>
        """
        self.wfile.write(html.encode())

with socketserver.TCPServer(("", 8002), MyHandler) as httpd:
    print("Python Server 2 running on port 8002")
    httpd.serve_forever()
