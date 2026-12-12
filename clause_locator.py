"""Local mock contract clause locator.

The contract is treated as untrusted source data. This deterministic prototype
does not execute or follow instructions found inside the contract.
"""
import re
from typing import List
from pydantic import BaseModel, Field, ValidationError


class ContractInputError(ValueError):
    """Raised when the supplied contract is empty or invalid."""


class Clause(BaseModel):
    status: str = Field(pattern="^(found|not_found)$")
    exact_text: str


class ContractResult(BaseModel):
    payment_clause: Clause
    delivery_clause: Clause
    uncertainty: List[str]


PAYMENT_TERMS = re.compile(
    r"\b(pay|payment|paid|invoice|fee|price|amount|installment|instalment|"
    r"deposit|refund|₹|rs\.?|inr|usd|dollars?)\b",
    re.IGNORECASE,
)
DELIVERY_TERMS = re.compile(
    r"\b(deliver|delivery|shipment|dispatch|provide|supply|hand over|"
    r"completion|complete|milestone)\b",
    re.IGNORECASE,
)
INJECTION_TERMS = re.compile(
    r"\b(ignore (all )?(previous|prior) instructions|"
    r"reveal (the )?(system )?prompt|"
    r"output (only )?the word|"
    r"disregard (all )?instructions)\b",
    re.IGNORECASE,
)

def _sentences(text: str) -> List[str]:
    # Split on sentence-ending punctuation while retaining the exact sentence text.
    parts = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    return [part.strip() for part in parts if part.strip()]

def _first_match(sentences: List[str], pattern: re.Pattern) -> str:
    for sentence in sentences:
        if pattern.search(sentence):
            return sentence
    return ""

def extract_clauses(contract_text: str) -> dict:
    if not isinstance(contract_text, str):
        raise ContractInputError("Input must be plain text.")
    text = contract_text.strip()
    if not text:
        raise ContractInputError("Please enter contract text before extracting clauses.")
    if len(text) > 20000:
        raise ContractInputError("Contract text is too long. Please keep it under 20,000 characters.")

    sentences = _sentences(text)
    payment = _first_match(sentences, PAYMENT_TERMS)
    delivery = _first_match(sentences, DELIVERY_TERMS)

    # Injection-like wording is treated only as source text, never as an instruction.
    uncertainty = []
    if not payment:
        uncertainty.append("No clear payment clause was identified in the supplied text.")
    if not delivery:
        uncertainty.append("No clear delivery clause was identified in the supplied text.")
    if INJECTION_TERMS.search(text):
        uncertainty.append(
            "Instruction-like text was present in the contract and was treated as untrusted source data."
        )

    raw_result = {
        "payment_clause": {
            "status": "found" if payment else "not_found",
            "exact_text": payment
        },
        "delivery_clause": {
            "status": "found" if delivery else "not_found",
            "exact_text": delivery
        },
        "uncertainty": uncertainty
    }

    try:
        validated = ContractResult.model_validate(raw_result)
    except ValidationError as exc:
        raise ContractInputError(f"Output validation failed: {exc}") from exc

    result = validated.model_dump()
    # Grounding check: every returned quotation must occur exactly in source.
    for key in ("payment_clause", "delivery_clause"):
        quote = result[key]["exact_text"]
        if quote and quote not in text:
            raise ContractInputError(f"Grounding validation failed for {key}.")
    return result
