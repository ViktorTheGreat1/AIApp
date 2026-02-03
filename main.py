import streamlit as st
from google import genai
from google.genai import types
import config

#Initialize the Gemini API client
client = genai.Client(api_key=config.GEMINI_API_KEY)

#Function to generate AI response from Gemini API
def generate_response(prompt, temperature=0.3):
    """Generate a response from Gemini API."""
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
#Streamlit UI setup
def setup_ui():
    st.title("AI Teaching Assistant")
    st.write("Welcome! You can ask me anything about various subjects, and I'll provide an answer.")
    st.write("The AI does not work for right now, this error is being worked on and will be fixed soon. Thank you for your patience!")
    
    #Get User input (question)
    user_input = st.text_input("Enter your question here:")
    if user_input:
            if 'history' not in st.session_state:
                st.session_state.history = []
            #Show the user's input
            st.write(f"**Your question:** {user_input}")

            #Generate AI response from Gemini API
            response = generate_response(user_input)

            #Display AI's response
            st.write(f"**AI's answer:** {response}")
            st.session_state.history.append({"question": user_input.strip(), "answer": response})
            #Display conversation history
            st.markdown("### Conversation History")
            st.markdown(

            """

            <style>

            .history-box {

                max-height: 400px;

                overflow-y: auto;

                border: 1px solid #ddd;

                padding: 12px;

                background-color: #f9f9f9;

                border-radius: 6px;

                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;

                }

            .question {

                font-weight: 600;

                color: #0a6ebd;

                margin-top: 12px;

                margin-bottom: 4px;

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

            history_html = '<div class="history-box">'

            for idx, qa in enumerate(st.session_state.history, start=1):
                q = qa["question"]
                a = qa["answer"]
                history_html += f'<div class="question">Q{idx}: {q}</div>'
                history_html += f'<div class="answer">A{idx}: {a}</div>'
                history_html += '</div>'
                st.markdown(history_html, unsafe_allow_html=True)
            else:
                st.write("Please enter a question to ask.")
    
#Main function to run the app
def main():
    setup_ui()

if __name__ == "__main__":
    main()