
import streamlit as st
from translator import translate_text

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="LangTransly | Language Assistant",
    page_icon="L",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- LANGUAGES ----------------

LANGUAGES = {
    "en": "English",
    "ur": "Urdu",
    "ar": "Arabic",
    "hi": "Hindi",
    "fr": "French",
    "de": "German",
    "es": "Spanish",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "zh-CN": "Chinese (Simplified)",
    "ja": "Japanese",
    "ko": "Korean",
    "tr": "Turkish",
    "bn": "Bengali",
    "pa": "Punjabi",
    "id": "Indonesian",
    "nl": "Dutch",
    "pl": "Polish",
    "sv": "Swedish",
    "th": "Thai",
    "vi": "Vietnamese",
    "el": "Greek",
    "fa": "Persian",
    "he": "Hebrew",
    "ro": "Romanian",
    "uk": "Ukrainian"
}

# ---------------- SESSION STATE ----------------

defaults = {
    "history": [],
    "translated_text": "",
    "input_text": "",
    "source_lang": "en",
    "target_lang": "ur",
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- CALLBACKS ----------------

def clear_translation():
    st.session_state.translated_text = ""


def swap_languages():
    old_source = st.session_state.source_lang
    st.session_state.source_lang = st.session_state.target_lang
    st.session_state.target_lang = old_source
    st.session_state.translated_text = ""


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
/* Overall page */
.stApp {
    background: #f7f5f2;
    color: #302b35;
}

.block-container {
    max-width: 1120px;
    padding-top: 2.6rem;
    padding-bottom: 2.5rem;
}

/* Typography */
h1 {
    color: #55416f !important;
    font-size: 2.45rem !important;
    font-weight: 700 !important;
    letter-spacing: -1.2px;
    margin-bottom: 0.2rem !important;
}

h2, h3 {
    color: #49385c !important;
    letter-spacing: -0.35px;
}

p, label, .stCaption {
    color: #625d66;
}

.subtitle {
    color: #77717b;
    font-size: 0.98rem;
    margin-top: 0.25rem;
    margin-bottom: 1.7rem;
}

.section-label {
    color: #655078;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.075em;
    margin-bottom: 0.55rem;
}

/* Dividers */
hr {
    border-color: #e3ded8 !important;
    margin-top: 1.4rem !important;
    margin-bottom: 1.4rem !important;
}

/* Panels */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #fffdfa;
    border: 1px solid #e7e1da;
    border-radius: 13px;
}

/* Text areas */
.stTextArea textarea {
    background: #fffdfa !important;
    color: #302b35 !important;
    border: 1px solid #ded8e2 !important;
    border-radius: 9px !important;
    font-size: 0.96rem !important;
    line-height: 1.65 !important;
    padding: 0.85rem !important;
}

.stTextArea textarea:focus {
    border-color: #8a75a0 !important;
    box-shadow: 0 0 0 1px #8a75a0 !important;
}

/* Language selectors */
.stSelectbox div[data-baseweb="select"] {
    background: #fffdfa;
    border-radius: 8px;
}

/* Buttons */
.stButton > button {
    border-radius: 8px;
    min-height: 42px;
    font-weight: 600;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

.stButton > button[kind="primary"] {
    background: #604b78;
    border: 1px solid #604b78;
    color: #ffffff;
}

.stButton > button[kind="primary"]:hover {
    background: #4e3c63;
    border-color: #4e3c63;
    color: #ffffff;
}

.stButton > button[kind="secondary"] {
    background: #f0ebf3;
    border: 1px solid #e0d7e8;
    color: #59456e;
}

.stButton > button[kind="secondary"]:hover {
    background: #e8e0ed;
    border-color: #cfc1dc;
    color: #49385c;
}

/* Translation result copy area */
div[data-testid="stCode"] {
    border: 1px solid #e7e1da;
    border-radius: 8px;
}

/* History */
div[data-testid="stExpander"] {
    background: #fffdfa;
    border: 1px solid #e7e1da;
    border-radius: 9px;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 9px;
}

/* Footer */
.custom-footer {
    text-align: center;
    color: #89828b;
    font-size: 0.8rem;
    line-height: 1.8;
    padding-top: 0.5rem;
}

/* Hide Streamlit chrome */
#MainMenu,
footer,
[data-testid="stStatusWidget"] {
    display: none;
}

/* Responsive */
@media (max-width: 700px) {
    .block-container {
        padding: 1.2rem 1rem 2rem;
    }

    h1 {
        font-size: 2rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    """
    <h1>LangTransly</h1>
    <div class="subtitle">
        Translate beyond language barriers. Simple, fast and accessible.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ---------------- LANGUAGE SELECTION ----------------

st.markdown(
    '<div class="section-label">LANGUAGE SETTINGS</div>',
    unsafe_allow_html=True
)

with st.container(border=True):
    source_col, swap_col, target_col = st.columns([5, 0.8, 5])

    with source_col:
        st.selectbox(
            "Translate from",
            options=list(LANGUAGES.keys()),
            format_func=lambda code: LANGUAGES[code],
            key="source_lang",
            on_change=clear_translation
        )

    with swap_col:
        st.write("")
        st.write("")
        st.button(
            "⇄",
            key="swap_languages",
            help="Swap source and target languages",
            use_container_width=True,
            on_click=swap_languages
        )

    with target_col:
        st.selectbox(
            "Translate to",
            options=list(LANGUAGES.keys()),
            format_func=lambda code: LANGUAGES[code],
            key="target_lang",
            on_change=clear_translation
        )


# ---------------- TRANSLATION WORKSPACE ----------------

st.write("")

input_col, output_col = st.columns(2, gap="large")

with input_col:
    st.markdown(
        '<div class="section-label">YOUR TEXT</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        input_text = st.text_area(
            "Enter your text",
            key="input_text",
            height=245,
            placeholder="Type or paste your text here...",
            label_visibility="collapsed",
            on_change=clear_translation
        )

        st.caption(f"{len(input_text)} characters")


with output_col:
    st.markdown(
        '<div class="section-label">TRANSLATION</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        if st.session_state.translated_text:
            st.code(
                st.session_state.translated_text,
                language=None,
                wrap_lines=True
            )
            st.caption("Use the copy icon in the result box to copy the translation.")
        else:
            st.text_area(
                "Translation result",
                value="Your translation will appear here.",
                height=245,
                disabled=True,
                label_visibility="collapsed"
            )
            st.caption("Your translated text will appear here.")


# ---------------- TRANSLATE ACTION ----------------

st.write("")

if st.button(
    "Translate text",
    type="primary",
    use_container_width=True
):
    source_lang = st.session_state.source_lang
    target_lang = st.session_state.target_lang
    input_text = st.session_state.input_text

    if not input_text.strip():
        st.warning("Please enter some text first.")

    elif source_lang == target_lang:
        st.warning("Please select two different languages.")

    else:
        try:
            with st.spinner("Translating..."):
                result = translate_text(
                    input_text,
                    source_lang,
                    target_lang
                )

            st.session_state.translated_text = result

            st.session_state.history.insert(
                0,
                {
                    "source": LANGUAGES[source_lang],
                    "target": LANGUAGES[target_lang],
                    "original": input_text,
                    "translated": result
                }
            )

            st.session_state.history = st.session_state.history[:10]

            st.rerun()

        except (ValueError, RuntimeError) as error:
            st.error(str(error))

        except Exception:
            st.error("Something went wrong. Please try again.")


# ---------------- RECENT TRANSLATIONS ----------------

st.divider()

st.subheader("Recent translations")
st.caption("Your latest translations in this session.")

if st.session_state.history:
    for index, item in enumerate(st.session_state.history):
        with st.expander(
            f"{item['source']}  →  {item['target']}"
        ):
            st.markdown("**Original text**")
            st.write(item["original"])

            st.markdown("**Translation**")
            st.write(item["translated"])

else:
    st.caption("No translations yet. Your recent translations will appear here.")

if st.session_state.history:
    st.write("")
    if st.button("Clear translation history", type="secondary"):
        st.session_state.history = []
        st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div class="custom-footer">
        Built with Python, Streamlit and MyMemory REST API<br>
        LangTransly · Language Assistant
    </div>
    """,
    unsafe_allow_html=True
)
