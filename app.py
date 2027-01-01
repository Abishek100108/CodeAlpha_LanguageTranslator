import io
import time
import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator
from gtts import gTTS

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="wide")

st.title("🌐 Language Translation Tool")
st.caption("CodeAlpha AI Internship — Task 1 | Translate text across languages with Copy & Text-to-Speech")

@st.cache_data
def get_languages():
    return GoogleTranslator().get_supported_languages(as_dict=True)

langs_dict = get_languages()
lang_names = [name.title() for name in langs_dict.keys()]

MYMEMORY_LOCALES = {
    "english": "en-GB",
    "tamil": "ta-IN",
    "hindi": "hi-IN",
    "french": "fr-FR",
    "german": "de-DE",
    "spanish": "es-ES",
    "japanese": "ja-JP",
    "korean": "ko-KR",
    "arabic": "ar-SA",
    "telugu": "te-IN",
    "kannada": "kn-IN",
    "malayalam": "ml-IN",
    "bengali": "bn-IN",
    "marathi": "mr-IN",
}

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""
if "target_code" not in st.session_state:
    st.session_state.target_code = "ta"
if "used_provider" not in st.session_state:
    st.session_state.used_provider = ""

provider = st.selectbox("Translation Engine", ["Auto (Google + Fallback)", "Google Translate", "MyMemory"])

col_src, col_tgt = st.columns(2)
with col_src:
    source_lang = st.selectbox("Source Language", ["Auto Detect"] + lang_names, index=0)
with col_tgt:
    default_tgt_idx = lang_names.index("Tamil") if "Tamil" in lang_names else 0
    target_lang = st.selectbox("Target Language", lang_names, index=default_tgt_idx)

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Input Text")
    input_text = st.text_area(
        "Enter text to translate",
        height=200,
        placeholder="Type or paste text here...",
        label_visibility="collapsed"
    )
    st.caption(f"Characters: {len(input_text)}")
    translate_clicked = st.button("Translate", type="primary", use_container_width=True)

def translate_with_fallback(text, src_lang_name, tgt_lang_name, src_code, tgt_code, mode):
    errors = []

    if mode in ("Auto (Google + Fallback)", "Google Translate"):
        for attempt in range(2):
            try:
                res = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
                if res:
                    return res, "Google Translate"
            except Exception as e:
                errors.append(f"Google: {e}")
                time.sleep(1.2)
        if mode == "Google Translate":
            raise RuntimeError(" | ".join(errors))

    # MyMemory requires explicit locale codes (e.g., en-GB, ta-IN)
    mm_src = "en-GB" if src_lang_name == "Auto Detect" else MYMEMORY_LOCALES.get(src_lang_name.strip().lower(), "en-GB")
    mm_tgt = MYMEMORY_LOCALES.get(tgt_lang_name.strip().lower(), tgt_code)
    try:
        res = MyMemoryTranslator(source=mm_src, target=mm_tgt).translate(text)
        if res:
            return res, "MyMemory (Fallback)"
    except Exception as e:
        errors.append(f"MyMemory ({mm_src} -> {mm_tgt}): {e}")

    raise RuntimeError(" | ".join(errors))

with right_col:
    st.subheader("Translated Text")
    if translate_clicked:
        if not input_text.strip():
            st.warning("Please enter some text before translating.")
        else:
            src_code = "auto" if source_lang == "Auto Detect" else langs_dict[source_lang.lower()]
            tgt_code = langs_dict[target_lang.lower()]
            try:
                with st.spinner("Translating..."):
                    result, engine = translate_with_fallback(
                        input_text, source_lang, target_lang, src_code, tgt_code, provider
                    )
                st.session_state.translated_text = result
                st.session_state.target_code = tgt_code
                st.session_state.used_provider = engine
            except Exception as e:
                st.error(f"Translation failed: {e}")

    if st.session_state.translated_text:
        if st.session_state.used_provider:
            st.caption(f"Engine used: {st.session_state.used_provider}")
        st.code(st.session_state.translated_text, language=None)
        st.caption(f"Characters: {len(st.session_state.translated_text)}")

        if st.button("🔊 Listen (Text-to-Speech)", use_container_width=True):
            try:
                tts = gTTS(text=st.session_state.translated_text, lang=st.session_state.target_code)
                audio_fp = io.BytesIO()
                tts.write_to_fp(audio_fp)
                audio_fp.seek(0)
                st.audio(audio_fp, format="audio/mp3")
            except Exception as e:
                st.warning(f"Text-to-Speech unavailable for this language: {e}")
    else:
        st.info("Your translated text will appear here.")