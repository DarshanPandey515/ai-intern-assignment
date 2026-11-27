import logging
import requests
import copy

logger = logging.getLogger(__name__)

API_URL = "https://jsonplaceholder.typicode.com/posts"

TIMEOUT_SECOND = 10
POST_LIMIT = 5


FALLBACK_DOCS = [
    {
        "doc_id": 0, 
        "title": "Fallback document 1",
        "content": "This is mock content used because the API was unavailable.",
        "word_count": 10
    },
    {
        "doc_id": -1, 
        "title": "Fallback document 2",
        "content": "A second mock document so downstream code still has data.",
        "word_count": 10
    },
]


def transform_post(post):
    return {
        "doc_id": post["id"],
        "title": post["title"].strip(),
        "content": post["body"].replace("\n", " ").strip(),
        "word_count": len(post["body"].split()),
    }


def fetch_posts(url=API_URL, limit=POST_LIMIT, timeout=TIMEOUT_SECOND):
    logger.info("Starting request to %s (timeout=%ss)", url, timeout)
    
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        posts = response.json()
        docs = [transform_post(p) for p in posts[:limit]]
    
    except requests.exceptions.Timeout:
        logger.warning("Request timed out after %ss. Using fallback data.", timeout)
        return copy.deepcopy(FALLBACK_DOCS)
    
    except requests.exceptions.ConnectionError as exc:
        logger.warning("Connection error: %s. Using fallback data.", exc)
        return copy.deepcopy(FALLBACK_DOCS)
    
    except requests.exceptions.HTTPError as exc:
        logger.warning("Bad HTTP status: %s. Using fallback data.", exc)
        return copy.deepcopy(FALLBACK_DOCS)

    except requests.exceptions.RequestException as exc:
        logger.warning("Request failed: %s. Using fallback data.", exc)
        return copy.deepcopy(FALLBACK_DOCS)
    
    except (ValueError, KeyError, TypeError) as exc:
        logger.warning("Unexpected response format: %r. Using fallback data.", exc)
        return copy.deepcopy(FALLBACK_DOCS)

    logger.info("Fetched and Transformed %d posts", len(docs))
    return docs


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    
    for doc in fetch_posts():
        print(doc["doc_id"], "|", doc["title"][:40], "|", doc["word_count"], "words")

if __name__ == "__main__":
    main()
