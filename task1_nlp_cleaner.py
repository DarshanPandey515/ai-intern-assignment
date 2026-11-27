import json
import logging
import re
from collections import Counter
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "support_tickets.json"
OUTPUT_FILE = BASE_DIR / "data" / "clean_tickets.json"

