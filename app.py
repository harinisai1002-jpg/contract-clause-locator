import json
import streamlit as st
from clause_locator import extract_clauses, ContractInputError

st.set_page_config(page_title="Contract Clause Locator", page_icon="📄", layout="centered")
st.title("📄 Contract Clause Locator")
st.caption("Generative AI assessment · Local mock prototype · Prompt v1.0")

st.info("Paste a fictional contract below. The prototype identifies payment and delivery sentences and quotes them exactly.")
contract = st.text_area(
    "Contract text",
    height=260,
    placeholder="Example: ABC Technologies agrees to pay ₹50,000 within 30 days of receiving the invoice. XYZ Solutions shall deliver the software within 45 days."
)

if st.button("Locate clauses", type="primary"):
    try:
        result = extract_clauses(contract)
        st.subheader("Extraction result")
        st.json(result)
        st.download_button(
            "Download JSON",
            data=json.dumps(result, ensure_ascii=False, indent=2),
            file_name="contract_analysis.json",
            mime="application/json",
        )
    except ContractInputError as exc:
        st.error(str(exc))

with st.expander("How this prototype works"):
    st.write(
        "This submission uses a deterministic local mock extractor rather than an external LLM/API. "
        "It applies keyword and pattern rules to identify likely clauses, validates the structured output, "
        "and checks that every quotation is an exact substring of the supplied contract."
    )
    st.write("Prompt version: v1.0")
