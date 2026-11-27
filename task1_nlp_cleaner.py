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

def clean_tickets(tickets):
    seen_ids = set()
    cleaned = []
    
    for ticket in tickets:
        ticket_id = ticket.get("ticket_id")
        
        if ticket_id in seen_ids:
            logger.info("Dropping duplicate ticket %s", ticket_id)
            continue
        
        seen_ids.add(ticket_id)

        query = ticket.get("query")
        
        if not isinstance(query, str) or not query.strip():
            logger.info("Dropping ticket %s: empty or missing query", ticket_id)
            continue

        text = strip_html(query)
        text = " ".join(text.split())  
        
        if not text:
            logger.info("Dropping ticket %s: nothing left after HTML removal", ticket_id)
            continue

        cleaned.append({**ticket, "query": text})
        
    return cleaned

def simple_stem(word):
    for suffix in ("ing", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            if suffix == "s" and word.endswith("ss"):
                return word

            return word[: -len(suffix)]

    return word


def preprocess_text(text, stem=False):
    text = text.lower()
    text = NON_ALNUM_RE.sub(" ", text)

    tokens = text.split()
    tokens = [t for t in tokens if t not in STOP_WORDS]

    if stem:
        tokens = [simple_stem(t) for t in tokens]

    return tokens
