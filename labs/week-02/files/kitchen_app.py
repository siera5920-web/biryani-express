"""A tiny stand-in for the order app: it answers on port 9000 only if it can read the menu."""
import datetime
import http.server
import sys

MENU, LOG = "/srv/kitchen/menu/menu.json", "/srv/kitchen/logs/app.log"


def log(message):
    with open(LOG, "a") as file:
        file.write(f"{datetime.datetime.now():%H:%M:%S} {message}\n")


def read_menu():
    with open(MENU, "rb") as file:
        return file.read()


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            body, code = read_menu(), 200
        except OSError as error:
            body, code = b"Sorry, no menu today\n", 500
            log(f"ERROR cannot read {MENU}: {error.strerror}")
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    try:
        read_menu()
    except OSError as error:
        log(f"ERROR cannot read {MENU}: {error.strerror}")
        log("ERROR the order app has stopped")
        sys.exit(1)
    log("INFO the order app is open on port 9000")
    http.server.ThreadingHTTPServer(("", 9000), Handler).serve_forever()
