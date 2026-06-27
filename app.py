from openai import OpenAI
import streamlit as st

client = OpenAI()  # 키는 .env / st.secrets에서 자동으로

def ask_ai(prompt):
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return res.choices[0].message.content

st.title("🔮 오늘의 운세")

name = st.text_input("이름을 입력하세요")

if st.button("운세 뽑기"):
    if name:
        result = ask_ai(f"{name}님을 위한 오늘의 운세를 한 문장으로 말해줘")
    else:
        result = ask_ai("오늘의 운세를 한 문장으로 말해줘")
    st.success(result)
