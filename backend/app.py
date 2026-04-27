#!/usr/bin/env python3

from http.server import BaseHTTPRequestHandler, HTTPServer

class HTTPServer_RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Hello from Effective Mobile!")
        else:
            self.send_response(404)
            self.end_headers()
    
try:
    port=8080
    print('starting server on port {}'.format(port))
    # Server settings
    # server_address = ("0.0.0.0", port)
    server_address = ('', port)
    server = HTTPServer(server_address, HTTPServer_RequestHandler)
    print('running server...')
    server.serve_forever()

except KeyboardInterrupt:
    print('^C received, shutting down the server')
    server.socket.close()
