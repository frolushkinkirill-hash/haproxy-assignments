import http.server
import socketserver

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        html = """
        <html>
            <body style="background: #2ecc7120; padding: 40px;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; background: white; border-radius: 10px;">
                    <h1 style="color: #2ecc71;">Python Server 3</h1>
                    <p><strong>Port:</strong> 9003</p>
                    <p><strong>Weight:</strong> 4</p>
                    <p><strong>Load Balancer:</strong> HAProxy L7</p>
                    <p>This is response from <strong>Server 3</strong></p>
                </div>
            </body>
        </html>
        """
        self.wfile.write(html.encode())

with socketserver.TCPServer(("", 9003), MyHandler) as httpd:
    print("Python Server 3 running on port 9003")
    httpd.serve_forever()
