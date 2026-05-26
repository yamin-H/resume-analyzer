import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from core.schema import ResumeAnalyze
from core.prompt import prompts
from memory.history import add_ai_message, add_human_message, get_history

load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
structured_model = model.with_structured_output(ResumeAnalyze)

st.title("Resume Analyzer")

resume = st.text_area("Past your resume details here")
description = st.text_area("Past your job description here")

if st.button("Analyze"):
    user_input = f"Analyze this resume: {resume} against this job description: {description}"
    add_human_message(user_input)
    response = structured_model.invoke(user_input)

    ai_summary = (
        f"Match score {response.match_score}"
        f"Strengths: {', '.join(response.strengths)}. "
        f"Missing skills: {', '.join(response.missing_skills)}. "
        f"Suggestion: {response.suggestion}"
    )
    add_ai_message(ai_summary)

    st.subheader("Analysis Result")
    st.metric("Match Score", f"{response.match_score}%")

    st.subheader("Strengths")
    for strength in response.strengths:
        st.success(strength)

    st.subheader("Missing Skills")
    for skill in response.missing_skills:
        st.error(skill)
    
    st.subheader("Suggestion")
    st.info(response.suggestion)

st.divider()
st.subheader("Ask a follow up question")
follow_up = st.text_input("Your question")

if st.button("Ask"):
    add_human_message(follow_up)
    formatted_prompt = prompts.format_messages(
        chat_history=get_history(),
        input=follow_up
    )

    answer = model.invoke(formatted_prompt)
    add_ai_message(answer.content)

    st.write(answer.content)