import streamlit as st

from translator import LANGUAGES, route, translate

st.set_page_config(page_title="Language Translation App", page_icon="🌍")
st.title("🌍 Language Translation App")
st.write("Translate text between 10 languages using open-source models that run locally.")

names = list(LANGUAGES)
left, right = st.columns(2)
source_name = left.selectbox("From", names, index=0)
target_name = right.selectbox("To", names, index=1)
source, target = LANGUAGES[source_name], LANGUAGES[target_name]

if len(route(source, target)) > 1:
    st.caption(f"{source_name} to {target_name} is translated through English.")

text = st.text_area("Text to translate", height=150)

if st.button("Translate", type="primary"):
    if source == target:
        st.warning("Choose two different languages.")
    elif not text.strip():
        st.warning("Enter some text to translate.")
    else:
        try:
            with st.spinner("Translating. The first use of a language pair downloads its model..."):
                result = translate(text, source, target)
        except OSError:
            st.error("The translation model could not be downloaded. Check your internet connection.")
        else:
            st.subheader("Translation")
            st.write(result)
