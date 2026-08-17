import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Translator", layout="centered")

st.title("Translator")
st.write("اكتب النص اللي عايز تترجمه، واختار اللغة المصدر واللغة الهدف.")

languages = {
    "العربية": "ar",
    "الإنجليزية": "en",
    "الفرنسية": "fr",
    "الإسبانية": "es",
    "الألمانية": "de",
    "الإيطالية": "it",
    "التركية": "tr",
    "اليابانية": "ja",
    "الصينية": "zh-CN",
    "الروسية": "ru",
}

col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("اللغة المصدر", list(languages.keys()), index=1)

with col2:
    target_lang = st.selectbox("اللغة الهدف", list(languages.keys()), index=0)

text_input = st.text_area("النص المراد ترجمته", height=150, placeholder="اكتب النص هنا...")

if st.button("ترجم", use_container_width=True):
    if text_input.strip() == "":
        st.warning("من فضلك اكتب نص للترجمة.")
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text_input)

            st.success("تمت الترجمة بنجاح ")
            st.text_area("النتيجة", value=translated, height=150)
        except Exception as e:
            st.error(f"حصل خطأ أثناء الترجمة: {e}")

st.markdown("---")
st.caption("مصنوع باستخدام Streamlit و deep-translator")
