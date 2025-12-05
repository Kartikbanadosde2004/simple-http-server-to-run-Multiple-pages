from http.server import BaseHTTPRequestHandler,HTTPServer
import os

class pages (BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            file= "home.html"
        elif self.path == "/about":
            file ="about.html"
        else:
            file =None
        
        if file:
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(open(file,"rb").read())

        else :
           self.send_response(200)
           self.end_headers()
           self.wfile.write(b"File cannot find out")

print("Server running at http://localhost:7000/")

print("Server running at http://localhost:7000/about")
HTTPServer(("localhost",7000), pages).serve_forever()
