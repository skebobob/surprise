from http.server import HTTPServer, SimpleHTTPRequestHandler


def run() -> None:
    address = ("127.0.0.1", 8000)
    httpd = HTTPServer(address, SimpleHTTPRequestHandler)
    print("Open http://127.0.0.1:8000 in your browser")
    httpd.serve_forever()


if __name__ == "__main__":
    run()
