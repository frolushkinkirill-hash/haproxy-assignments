import http.server
import socketserver

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        html = """
        <html>
            <body style="background: #e8f4f8; padding: 40px;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; background: white; border-radius: 10px;">
                    <h1 style="color: #3498db;">Python Server 1</h1>
                    <p><strong>Port:</strong> 8001</p>
                    <p><strong>Load Balancer:</strong> HAProxy L4</p>
                    <p>This is response from <strong>Server 1</strong></p>
                </div>
            </body>
        </html>
        """
        self.wfile.write(html.encode())

with socketserver.TCPServer(("", 8001), MyHandler) as httpd:
    print("Python Server 1 running on port 8001")
    httpd.serve_forever()
