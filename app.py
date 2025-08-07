import os
import textwrap
import streamlit as st
from openai import OpenAI


def get_api_key() -> str | None:
    sidebar_key = st.session_state.get("__openai_key")
    if sidebar_key:
        return sidebar_key
    env_key = os.getenv("OPENAI_API_KEY")
    return env_key


def make_client() -> OpenAI | None:
    api_key = get_api_key()
    if not api_key:
        return None
    return OpenAI(api_key=api_key)


def summarize_text(client: OpenAI, text: str, min_words: int, max_words: int, temperature: float = 0.2) -> str:
    system_prompt = (
        "You are a skilled technical editor. Summarize the user's text clearly and concisely. "
        f"Aim for {min_words}-{max_words} words, preserving key facts. Avoid fluff, hedging, and emojis."
    )

    user_prompt = (
        "Summarize the following text. Output only the summary, no preamble or headings.\n\n" + text.strip()
    )

    response = client.chat.completions.create(
        model=os.getenv("OPENAI_SUMMARY_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=temperature,
        max_tokens=800,
    )

    return (response.choices[0].message.content or "").strip()


st.set_page_config(page_title="AI Summarizer", page_icon="🧠", layout="centered")
st.title("🧠 AI Text Summarizer")
st.caption("Powered by OpenAI API")

with st.sidebar:
    st.subheader("API Settings")
    st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-...",
        key="__openai_key",
        help="Your key is kept only in this session and not stored on the server.",
    )
    st.selectbox(
        "Model",
        options=["gpt-4o-mini", "gpt-4o", "gpt-4.1-mini"],
        index=0,
        key="__model_choice",
        help="Override via OPENAI_SUMMARY_MODEL env var.",
    )

example_text = textwrap.dedent(
    """
    The Apollo program was a series of space missions undertaken by NASA between 1961 and 1972, with the goal of landing humans on the Moon and bringing them safely back to Earth. The program succeeded with Apollo 11 in July 1969, when Neil Armstrong and Buzz Aldrin became the first humans to set foot on the lunar surface, while Michael Collins orbited above in the command module. Subsequent missions further explored the Moon, gathered scientific data, and tested technologies crucial for future space exploration.
    """
).strip()

input_text = st.text_area(
    label="Enter text to summarize",
    value=example_text,
    height=220,
    placeholder="Paste or type your text here...",
)

col1, col2, col3 = st.columns(3)
with col1:
    min_words = st.number_input("Min words", min_value=20, max_value=300, value=60, step=5)
with col2:
    max_words = st.number_input("Max words", min_value=30, max_value=500, value=150, step=10)
with col3:
    temperature = st.slider("Creativity", min_value=0.0, max_value=1.0, value=0.2, step=0.05)

summarize_clicked = st.button("Summarize", type="primary")

if summarize_clicked:
    if not input_text.strip():
        st.warning("Please enter some text.")
    else:
        client = make_client()
        if client is None:
            st.error("Missing OpenAI API key. Add it in the sidebar or set OPENAI_API_KEY.")
        else:
            with st.spinner("Generating summary..."):
                try:
                    # Respect user's sidebar model selection if set
                    chosen_model = st.session_state.get("__model_choice")
                    if chosen_model:
                        os.environ["OPENAI_SUMMARY_MODEL"] = chosen_model

                    summary = summarize_text(
                        client=client,
                        text=input_text,
                        min_words=int(min_words),
                        max_words=int(max_words),
                        temperature=float(temperature),
                    )
                    st.subheader("Summary")
                    st.write(summary)
                except Exception as ex:
                    st.error(f"Failed to summarize: {ex}")

st.markdown("---")
st.caption(
    "Tip: Paste 3–10 paragraphs. Provide your OpenAI API key in the sidebar. Model can be changed in the sidebar."
)