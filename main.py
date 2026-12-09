import json
import streamlit as st

from extractor import extract_information


st.set_page_config(
    page_title="AI Information Extractor",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 AI Information Extractor")
st.write(
    "Extract meaningful information from unstructured text "
    "using a locally running language model."
)

st.caption("Powered by Ollama, Llama 3.2, Pydantic and Streamlit.")

user_text = st.text_area(
    "Paste text to analyse",
    height=250,
    placeholder=(
        "Example: My name is Rahul Kumar. I study Information Science. "
        "I know Python and SQL and live in Bangalore."
    ),
)

if st.button("Extract information", type="primary"):
    if not user_text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            with st.spinner("Extracting information..."):
                result = extract_information(user_text)

            st.success("Extraction completed.")

            left, right = st.columns(2)
            with left:
                st.write("**Name:**", result.name or "Not found")
                st.write("**Email:**", result.email or "Not found")
                st.write("**Phone:**", result.phone or "Not found")
                st.write("**Education:**", result.education or "Not found")
            with right:
                st.write("**Experience:**", result.experience or "Not found")
                st.write("**Location:**", result.location or "Not found")
                st.write("**Skills:**", ", ".join(result.skills) or "Not found")

            st.subheader("Summary")
            st.info(result.summary or "Not available")

            json_data = result.model_dump()
            st.subheader("Structured JSON")
            st.json(json_data)

            st.download_button(
                "Download JSON",
                data=json.dumps(json_data, indent=2),
                file_name="extracted_information.json",
                mime="application/json",
            )

        except Exception as exc:
            st.error(f"Extraction failed: {exc}")
            st.info(
                "Check that Ollama is installed and running, and that "
                "`llama3.2` has been downloaded."
            )
