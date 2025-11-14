from http.server import BaseHTTPRequestHandler
import json
from transformers import pipeline

translator = pipeline("translation", model="Helsinki-NLP/opus-mt-mul-zh")

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length'))
        body = self.rfile.read(length)
        data = json.loads(body)

        text = data.get("text", "")

        result = translator(text)[0]["translation_text"]

        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"translation": result}).encode())
