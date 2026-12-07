from pathlib import Path
import json
from html.parser import HTMLParser

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []

    def handle_data(self, data):
        data = data.strip()
        if data:
            self.text.append(data)

html = Path("source.html").read_text(encoding="utf-8")

parser = PageParser()
parser.feed(html)

Path("parsed.json").write_text(
    json.dumps(parser.text, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("HTML parsing completed")
