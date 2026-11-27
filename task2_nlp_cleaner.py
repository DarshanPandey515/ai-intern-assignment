import logging
import requests


logger = logging.getLogger(__name__)

API_URL = "https://jsonplaceholder.typicode.com/posts"

TIMOUT_SECONDS = 10
POST_LIMIT = 5