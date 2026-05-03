import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

st.set_page_config(page_title="AI Resume Reviewer", page_icon="📄")
st.title("📄 AI Resume Reviewer")

resume = st.text_area("Resume", height=300)
job_des = st.text_area("Job Description", height=300)

if st.button("Analyze Resume"):

    if not resume or not job_des:
        st.warning("Please fill both fields")

    else:
        prompt = f"""
Analyze the resume:

RESUME:
{resume}

JOB DESCRIPTION:
{job_des}
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

        st.markdown("### AI Analysis")
        st.write(result)