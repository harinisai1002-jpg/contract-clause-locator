# Implementation Notes

## 1. Objective
Build a standalone prototype that locates payment and delivery clauses in fictional contract text and quotes the exact source text.

## 2. Architecture
- `app.py`: Streamlit user interface, input, JSON display, JSON download.
- `clause_locator.py`: input checks, sentence splitting, keyword matching, Pydantic validation, exact-source grounding check.
- `prompt_v1.txt`: versioned model prompt specification.
- `tests/test_clause_locator.py`: five acceptance tests.

## 3. Processing flow
1. Receive contract text from the Streamlit text area.
2. Reject non-string, empty, or over-20,000-character input.
3. Split the text into candidate sentences.
4. Identify the first sentence matching payment-related terms.
5. Identify the first sentence matching delivery-related terms.
6. Return `found` or `not_found` and the exact matched sentence.
7. Record missing clauses and instruction-like text as uncertainty.
8. Validate the output structure using Pydantic.
9. Confirm each quoted sentence is an exact substring of the original input.
10. Display and allow download of JSON.

## 4. Prompt versioning
Prompt v1.0 is stored in `prompt_v1.txt`. It instructs a future model to treat the contract as untrusted source data, quote exact text, avoid invented facts, report missing clauses, and return the defined JSON fields.

## 5. Validation and fallback
Invalid or empty input produces a clear error. Missing clauses produce `not_found` and an empty quote. Pydantic validates the output structure. A grounding check rejects any quote that is not present exactly in the input.

## 6. Tests
Five tests cover:
1. Both clauses present.
2. Payment present and delivery absent.
3. Neither clause present.
4. Empty input.
5. Instruction-injection wording alongside valid clauses.

Run using `pytest -q`.

## 7. Model settings
No external model is configured. The current implementation is a deterministic local mock; therefore temperature, model name, token limit, and API settings are not applicable. This avoids API keys and network dependency.

## 8. Limitations
- Keyword rules may miss clauses with unusual wording.
- The first matching sentence is returned; complex contracts may contain multiple relevant clauses.
- This is an educational prototype, not legal advice or production contract review.
- Prompt v1.0 is documented but is not executed against an LLM in this mock version.

## 9. Possible improvements
Connect an approved LLM, retain source offsets, support multiple clauses, add PDF upload, and compare model output against a stricter schema and source-grounding checks.
