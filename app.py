
import streamlit as st
from translator import translate_text

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="LangTransly | Language Assistant",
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
    "last_source": "",
    "last_target": "",
    "last_input": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* App background */
.stApp {
    background: #f7f5f2;
    color: #292333;
}

/* Main width */
.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main heading */
h1 {
    color: #60458c !important;
    font-size: 2.5rem !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #49336d !important;
}

/* Subtitle */
.subtitle {
    color: #777080;
    font-size: 1rem;
    margin-top: -12px;
    margin-bottom: 24px;
}

/* Section labels */
.section-label {
    color: #60458c;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    margin-bottom: 8px;
}

/* Translation panels */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #fffdfa;
    border: 1px solid #e6deed;
    border-radius: 16px;
    padding: 16px;
}

/* Text areas */
.stTextArea textarea {
    background: #fffdfa !important;
    border: 1px solid #ded5e8 !important;
    border-radius: 12px !important;
    color: #292333 !important;
    font-size: 1rem !important;
    line-height: 1.6 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background: #fffdfa;
    border-radius: 10px;
}

/* Buttons */
.stButton > button {
    background: #60458c;
    color: white;
    border: 1px solid #60458c;
    border-radius: 10px;
    min-height: 42px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #49336d;
    color: white;
    border-color: #49336d;
}

/* Secondary buttons */
button[kind="secondary"] {
    background: #eee8f5;
    color: #60458c;
    border-color: #ded5e8;
}

/* Dividers */
hr {
    border-color: #e5ddeb;
}

/* History expanders */
div[data-testid="stExpander"] {
    background: #fffdfa;
    border: 1px solid #e6deed;
    border-radius: 12px;
}

/* Success and info messages */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Footer */
.custom-footer {
    text-align: center;
    color: #81788b;
    font-size: 0.82rem;
    padding: 18px 0 5px;
}

/* Hide default menu and footer */
#MainMenu,
footer,
[data-testid="stStatusWidget"] {
    display: none;
}

/* Responsive layout */
@media (max-width: 700px) {
    .block-container {
        padding: 1rem 1rem 2rem;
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
    <div>
        <h1> LangTransly</h1>
        <div class="subtitle">
            Translate beyond language barriers.
            Simple, fast and accessible translation.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------------- LANGUAGE SELECTION ----------------

st.markdown(
    '<div class="section-label">CHOOSE LANGUAGES</div>',
    unsafe_allow_html=True
)

source_col, swap_col, target_col = st.columns([5, 1, 5])

with source_col:
    st.selectbox(
        "Translate from",
        options=list(LANGUAGES.keys()),
        format_func=lambda code: LANGUAGES[code],
        key="source_lang"
    )

with swap_col:
    st.write("")
    st.write("")
    if st.button("⇄", use_container_width=True, help="Swap languages"):
        old_source = st.session_state.source_lang
        st.session_state.source_lang = st.session_state.target_lang
        st.session_state.target_lang = old_source
        st.session_state.translated_text = ""
        st.rerun()

with target_col:
    st.selectbox(
        "Translate to",
        options=list(LANGUAGES.keys()),
        format_func=lambda code: LANGUAGES[code],
        key="target_lang"
    )

st.divider()

# ---------------- TRANSLATION WORKSPACE ----------------

input_col, output_col = st.columns(2, gap="large")

with input_col:
    st.markdown(
        '<div class="section-label">YOUR TEXT</div>',
        unsafe_allow_html=True
    )

    input_text = st.text_area(
        "Enter your text",
        key="input_text",
        height=230,
        placeholder="Type or paste your text here...",
        label_visibility="collapsed"
    )

    st.caption(f"Characters: {len(input_text)}")

with output_col:
    st.markdown(
        '<div class="section-label">TRANSLATION</div>',
        unsafe_allow_html=True
    )

    if st.session_state.translated_text:
        st.text_area(
            "Translated result",
            value=st.session_state.translated_text,
            height=230,
            disabled=True,
            label_visibility="collapsed"
        )
    else:
        st.text_area(
            "Translated result",
            value="Your translation will appear here...",
            height=230,
            disabled=True,
            label_visibility="collapsed"
        )

    if st.session_state.translated_text:
        st.caption("Copy your translation:")
        st.code(
            st.session_state.translated_text,
            language=None
        )

# ---------------- TRANSLATE ACTION ----------------

st.write("")

if st.button("  Translate Text", use_container_width=True):

    source_lang = st.session_state.source_lang
    target_lang = st.session_state.target_lang
    input_text = st.session_state.input_text

    if not input_text.strip():
        st.warning("Please enter some text first.")

    elif source_lang == target_lang:
        st.warning("Please select two different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    source_lang,
                    target_lang
                )

            st.session_state.translated_text = result
            st.session_state.last_input = input_text
            st.session_state.last_source = source_lang
            st.session_state.last_target = target_lang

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

            st.success("Translation completed successfully!")
            st.rerun()

        except (ValueError, RuntimeError) as error:
            st.error(str(error))

        except Exception as error:
            st.error(f"Something went wrong: {error}")

# ---------------- RECENT TRANSLATIONS ----------------

st.divider()

st.subheader(" Recent Translations")

if st.session_state.history:

    for index, item in enumerate(st.session_state.history):

        with st.expander(
            f"{item['source']}  →  {item['target']}"
        ):
            st.markdown("**Original text**")
            st.write(item["original"])

            st.markdown("**Translated text**")
            st.write(item["translated"])

else:
    st.info("Your recent translations will appear here.")

if st.session_state.history:
    if st.button(" Clear Translation History"):
        st.session_state.history = []
        st.rerun()

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div class="custom-footer">
        Built with Python, Streamlit & MyMemory REST API
        <br><br>
         LangTransly | Language Assistant
    </div>
    """,
    unsafe_allow_html=True
)
