import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load env
load_dotenv()

# Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Page config
st.set_page_config(page_title="AI Code Explainer", layout="wide")

st.title("💻 AI Code Explainer Tool")
st.markdown("Understand code in seconds with step-by-step explanations.")

# Sidebar settings
st.sidebar.header("⚙️ Settings")

language = st.sidebar.selectbox(
    "Programming Language",
    ["Python", "Java", "JavaScript", "C++", "Other"]
)

mode = st.sidebar.radio(
    "Explanation Mode",
    ["Beginner", "Advanced"]
)

bug_detection = st.sidebar.checkbox("Enable Bug Detection", value=True)

# Code input
code_input = st.text_area("Paste your code here", height=300)

# Prompt builder
def build_prompt(code, language, mode, bug_detection):
    prompt = f"""
Analyze the following {language} code and explain it.

Explanation mode: {mode}

Requirements:
"""

    if mode == "Beginner":
        prompt += """
- Use simple language
- Explain each line step-by-step
- Avoid jargon
"""
    else:
        prompt += """
- Provide detailed technical explanation
- Explain logic, complexity, and patterns
"""

    if bug_detection:
        prompt += """
- Identify bugs or potential issues
- Suggest improvements
"""

    prompt += f"\n\nCode:\n{code}"
    return prompt

# Generate button
if st.button("Explain Code"):
    if not code_input.strip():
        st.warning("⚠️ Please paste some code")
    else:
        with st.spinner("Analyzing code..."):
            try:
                prompt = build_prompt(code_input, language, mode, bug_detection)

                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",  # Groq model
                    messages=[
                        {"role": "system", "content": "You are an expert programming tutor."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3
                )

                explanation = response.choices[0].message.content

                st.subheader("📘 Explanation")
                st.write(explanation)

                st.download_button(
                    label="Download Explanation",
                    data=explanation,
                    file_name="code_explanation.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Error: {e}")