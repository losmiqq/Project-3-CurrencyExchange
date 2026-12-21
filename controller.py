from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs
from router import route
import re
from view import render_error


class LosmiqServer(BaseHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PATCH, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_GET(self) -> None:
        self._dispatch("GET")
    def do_POST(self) -> None:
        self._dispatch("POST")
    def do_PATCH(self) -> None:
        self._dispatch("PATCH")


    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.end_headers()


    def _dispatch(self, method: str) -> None:
        params, handler = route(self.path, method)

        if handler is None:
            message = "Not found"
            response = render_error(message)
            self.send_json_response(response, status_code=404)
            return
        handler(self, **params)



    def send_json_response(self, data: str, status_code=200) -> None:
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(data.encode("utf-8"))


    def is_valid_currency_code(self, code: str) -> bool:
        return bool(re.fullmatch(r"[A-Z]{3}", code))


    def read_form(self) -> dict[str, list[str]] | None:
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0:
            return None
        body = self.rfile.read(length).decode("utf-8")
        return parse_qs(body)
