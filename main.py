import io
from groq import generate_response
import re
import streamlit as st

CSS= """
<style>
.history-wrap {max-height: 420px; overflow-y:auto; padding-right: 6px}
.qu-card{
    boorder:1px solid #e6e6e6;
    background: #ffffff;
    border-radius: 10px;
    padding: 14px 16px;
    margin: 10px 0;
    box-shadow: 0 1xp 2px rgba(0,0,0,0.04);
}
.q{font-weight:700; color:#0a6ebd: margin-bottom:8px;}
.a{white-space:pre-wrap: color-#333; line-height:1.5;}
</style>
"""
def export_bytes(history):
    text="".join([f"Q{i}: {h['question']}\nA{i}: {h['answer']}\n\n" for i, h in enumerate(history, 1)])
    return io.BytesIO(text.encode("utf-8"))
def setup_ui():
    st.set_page_config(page_title="AI Teching Assistant", layout="centered")
    st.title("AI Teaching Assistant")
    st.write("Ask me anything about various subjects, and I'll provide an insightful answer.")
    st.session_state.setdefault("history", [])
    col_clear, col_export= st.columns([1,2])
    with col_clear:
        if st.button("Clear Conversation"):
            st.session_state.history= []
            st.write("Ask me anything about various subjects, and I'll provide an insightful answer.")
    with col_export:
        if st.session_state.history:
            export_text= ""
            for idx, qa in enumerate(st.session_state.history,start=1):
                export_text += f"Q{idx}: {qa['question']}\nA{idx}: {qa['answer']}           \n\n"
                bio= io.BytesIO()
                bio.write(export_text.encode("utf-8"))
                bio.seek(0)
            st.download_button(
               label= "Export Chat History",
               data= bio,
               file_name= "AI_texting_assistant_conversation.txt",
               mime= "text/plain",
              )
    user_input= st.text_input("Enter your question here.")
    if st.button("Ask"):
        q=user_input.strip()
        if q:
            with st.spinner("Generating response"):
                response= generate_response(q,temperature=.3, max_tokens=2048)
            st.session_state.history.append({"question":user_input.strip(),"answer":response})
        else:
            st.warning("Please enter a question before ")
        st.markdown('### Conversation History')
    st.markdown(
        """
        <style>
        .history-box {
            max-height:400px;                    overflow-y:auto;
            border: 1 px solid #ddd;
            padding:12px;
            background-color:#f9f9f9;
            border-radius:6px;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;                }
        .question {
            font-weight: 600;
            color: #0a6ebd;
            margin-top:12px
            margin-bottom:4px
            }
        .answer {
            margin-bottom: 16px;
            white-space: pre-wrap;
            color: #333;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    history_html= '<div class="history-box">'
    for idx, qa in enumerate(st.session_state.history, start=1):
        history_html += f'<divclass="question">Q{idx}:{qa["question"]}</div>'
        history_html += f'<divclass="answer">A{idx}:{qa["answer"]}</div>'
    history_html += "</div>"
    st.markdown(history_html, unsafe_allow_html=True)
def main():
    setup_ui()
if __name__=="__main__":
    main()