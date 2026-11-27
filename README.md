# AI Intern Take-Home Assignment

Python solutions for data cleaning, basic NLP, API integration, and written answers covering prompt engineering, RAG, and AI safety.

## Project structure

```text
.
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

Clone the repository and install the dependencies:

```bash
git clone <your-repo-url>
cd <repo-folder>

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
# Part 1: clean and analyze support tickets
python task1_nlp_cleaner.py

# Part 2: fetch posts from the public API
python task2_api_client.py
```

Part 1 uses Python's standard library. Part 2 requires `requests`.

## Part 1 - Data Cleaning & Basic NLP

`task1_nlp_cleaner.py` handles the support ticket dataset.

- `clean_tickets(tickets)`: removes duplicate `ticket_id`s, keeps the first occurrence, filters tickets with missing or empty queries, and removes HTML tags.
- `preprocess_text(text, stem=False)`: lowercases text, removes punctuation, tokenizes it, and filters common English stop words.
- `analyze_tickets(cleaned_tickets)`: counts tickets by category, prints the top 5 keywords, and saves the cleaned and tokenized records to `data/cleaned_tickets.json`.

**Result on the sample data:**

```text
Tickets per category: {'IT': 3, 'HR': 2, 'Finance': 1}
Top 5 keywords: vpn (2), days (2), reset (1), password (1), urgent (1)
```

## Part 2 - Public API Client

`task2_api_client.py` fetches posts from JSONPlaceholder:

`https://jsonplaceholder.typicode.com/posts`

The script:

- Sends a GET request with a 10-second timeout.
- Extracts the first 5 posts and maps them into `{doc_id, title, content, word_count}`.
- Uses `raise_for_status()` to catch HTTP errors.
- Handles timeouts, connection errors, HTTP errors, invalid JSON, and unexpected response formats.
- Logs request start, success, and failure using Python's `logging` module.
- Returns 2 mock documents if the API request fails, keeping the output format consistent.

The fallback can be tested by disabling the network connection or passing an invalid URL:

```python
fetch_posts("https://bad-host.invalid/posts")
```

## Part 3 - Prompt Engineering, RAG & AI Safety

`ANSWERS.md` contains my written responses to the three scenarios:

- **Prompt engineering:** grounding an HR FAQ assistant in the provided context, handling questions the handbook does not answer, and understanding temperature and top_p.
- **RAG chunking:** why large documents should be split into smaller chunks and why overlap helps preserve context.
- **AI safety:** identifying prompt injection and practical ways to protect the assistant.

## Assumptions

- I started with the stop-word examples in the assignment and added common words such as `a`, `an`, `of`, `in`, and `with`. Keyword counts depend on this list.
- Invalid tickets (missing, empty, or whitespace-only queries, and those left empty after HTML removal) are filtered out first. Duplicate `ticket_id`s are then removed, keeping the first valid occurrence.
- When multiple keywords have the same frequency, their original order of appearance is used.
- Punctuation is replaced with spaces rather than deleted, so words do not get joined together. For example, `Wi-Fi` becomes `wi fi`.
- HTML tags are replaced with spaces, followed by whitespace cleanup.
- Stemming is optional and disabled by default.
- Fallback documents use the same structure as API documents, with IDs `0` and `-1`.

## Challenges & limitations

- I used regex for HTML tag removal because the sample data only contains simple tags. It is not suitable for parsing arbitrary HTML.
- The optional stemmer uses basic suffix rules. It can produce imperfect results, such as `employees` becoming `employe`.
- Hyphenated terms are split during preprocessing. Preserving compound terms would require a more advanced tokenizer.
- The API client does not retry failed requests. Exponential backoff would be useful in a production implementation.
- API failures are logged, but downstream code cannot directly distinguish fallback data from real API data. A fallback indicator would make this clearer.