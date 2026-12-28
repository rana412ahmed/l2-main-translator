import streamlit as st
import requests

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


def split_text(text, max_bytes=450):
    """بيقسم النص لأجزاء صغيرة لأن الخدمة الاحتياطية ليها حد أقصى."""
    parts, current = [], ""
    for char in text:
        if len((current + char).encode("utf-8")) > max_bytes:
            cut = current.rfind(" ") + 1 or len(current)
            parts.append(current[:cut])
            current = current[cut:]
        current += char
    parts.append(current)
    return [p for p in parts if p.strip()]


def google_translate(text, source, target):
    response = requests.post(
        "https://translate.googleapis.com/translate_a/single",
        params={"client": "gtx", "sl": source, "tl": target, "dt": "t"},
        data={"q": text},
        timeout=10,
    )
    response.raise_for_status()
    return "".join(item[0] for item in response.json()[0] if item[0])


def mymemory_translate(text, source, target):
    results = []
    for part in split_text(text):
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": part, "langpair": f"{source}|{target}"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        if str(data.get("responseStatus")) != "200":
            raise RuntimeError(data.get("responseDetails", "MyMemory error"))
        results.append(data["responseData"]["translatedText"])
    return " ".join(results)


def translate(text, source, target):
    if source == target:
        return text
    try:
        return google_translate(text, source, target)
    except Exception:
        # لو جوجل وقعت أو رفضت الطلب، نجرب الخدمة الاحتياطية
        return mymemory_translate(text, source, target)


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
            with st.spinner("جاري الترجمة..."):
                translated = translate(
                    text_input, languages[source_lang], languages[target_lang]
                )

            st.success("تمت الترجمة بنجاح ")
            st.text_area("النتيجة", value=translated, height=150)
        except Exception as e:
            st.error(f"حصل خطأ أثناء الترجمة: {e}")

st.markdown("---")
st.caption("مصنوع باستخدام Streamlit و Google Translate / MyMemory")
