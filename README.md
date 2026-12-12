# Contract Clause Locator

A fictional, standalone Generative AI assessment prototype that identifies payment and delivery clauses in mock contract text and quotes source sentences.

## Features
- Streamlit text input and JSON display/download
- Payment and delivery clause detection
- Exact source sentence quotations
- Explicit `found` / `not_found` status
- Pydantic output validation
- Empty and oversized input validation
- Instruction-like text treated as untrusted contract data
- Five pytest acceptance tests
- Versioned prompt in `prompt_v1.txt`

## Important implementation limitation
This version uses deterministic keyword/pattern rules as a local mock. It does **not** call a live LLM and should not be described as a production legal AI system. The prompt file documents the intended model instructions for a future LLM integration. Rule-based detection can miss clauses expressed with unusual wording or select a sentence that mentions a keyword without creating a legal obligation.

## Setup
Python 3.10+ recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Install:
```bash
pip install -r requirements.txt
```

Run tests:
```bash
pytest -q
```

Run app:
```bash
streamlit run app.py
```

## Output contract
The app returns:
- `payment_clause.status` and `payment_clause.exact_text`
- `delivery_clause.status` and `delivery_clause.exact_text`
- `uncertainty` list

All returned quotations are checked to ensure they occur verbatim in the input.
