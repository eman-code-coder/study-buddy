import streamlit as st
import re
import random

st.set_page_config(page_title="Study Buddy", page_icon="📚")
st.title("📚 Study Buddy - Quiz Generator")
st.write("Apne notes likhein, aur Summary, Flashcards aur Quiz hasil karein!")

notes = st.text_area("Yahan apne Notes likhein:", height=200)

if st.button("Generate"):
    if not notes:
        st.warning("Pehle notes likhein!")
    else:
        sentences = re.split(r'\.\s+', notes.strip())
        sentences = [s.strip() for s in sentences if len(s) > 20]
        st.subheader("1. Summary")
        st.write(". ".join(sentences[:3]) + ".")
        st.subheader("2. Flashcards")
        for s in sentences[:3]:
            st.info(f"Q: Is ka matlab kya hai?")
            st.success(f"A: {s}")
        st.subheader("3. Quiz")
        if sentences:
            q_sentence = sentences[0]
            words = q_sentence.split()
            answer = words[3] if len(words) > 3 else words[0]
            question = q_sentence.replace(answer, "_____")
            st.write(f"Q: {question}")
            options = [answer, "Photosynthesis", "Oxygen", "Water"]
            random.shuffle(options)
            choice = st.radio("Apna jawab chunein:", options)
            if st.button("Check Answer"):
                if choice == answer:
                    st.success("Sahi Jawab! 🎉")
                else:
                    st.error(f"Galat! Sahi jawab hai: {answer}")
