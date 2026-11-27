import json
import logging
import re
from collections import Counter
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "support_tickets.json"
OUTPUT_FILE = BASE_DIR / "data" / "cleaned_tickets.json" 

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
        query = ticket.get("query")
        
        if not isinstance(query, str) or not query.strip():
            logger.info("Dropping ticket %s: empty or missing query", ticket_id)
            continue
        
        text = strip_html(query)
        text = " ".join(text.split())  
        
        if not text:
            logger.info("Dropping ticket %s: nothing left after HTML removal", ticket_id)
            continue
        
        if ticket_id in seen_ids:
            logger.info("Dropping duplicate ticket %s", ticket_id)
            continue
        
        seen_ids.add(ticket_id)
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


def analyze_tickets(cleaned_tickets, output_path=OUTPUT_FILE, top_n=5):
    category_counts = Counter(t["category"] for t in cleaned_tickets)

    keyword_counts = Counter()
    records = []

    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket["query"])
        keyword_counts.update(tokens)
        records.append({**ticket, "tokens": tokens})

    top_keywords = keyword_counts.most_common(top_n)

    print("Tickets per category:", dict(category_counts))
    print(f"Top {top_n} keywords:")

    for word, count in top_keywords:
        print(f"  {word}: {count}")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    logger.info("Saved %d records to %s", len(records), output_path)

    return {"category_counts": dict(category_counts), "top_keywords": top_keywords}



def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    tickets = load_tickets()
    cleaned = clean_tickets(tickets)

    logger.info("%d raw tickets -> %d valid tickets", len(tickets), len(cleaned))

    analyze_tickets(cleaned)


if __name__ == "__main__":
    main()
