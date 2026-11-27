import json
import logging
import re
from collections import Counter
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "support_tickets.json"
OUTPUT_FILE = BASE_DIR / "data" / "clean_tickets.json"


STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to", "from", "or", "can", "how", "what", "after", "a", "an", "of", "in", "for", "with", "are", "be", "it", "me", "we", "our", "you", "your", "at", "by", "get", "does", "many",
}

HTML_TAG_RE = re.compile(r"<[^>]+>")
NON_ALNUM_RE = re.compile(r"[^a-z0-9\s]")



def load_tickets(path=INPUT_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def strip_html(text):
    return HTML_TAG_RE.sub(" ", text)
