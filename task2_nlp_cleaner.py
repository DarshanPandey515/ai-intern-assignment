import logging
import requests


logger = logging.getLogger(__name__)

API_URL = "https://jsonplaceholder.typicode.com/posts"

TIMOUT_SECONDS = 10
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
