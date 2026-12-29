import anthropic
import streamlit as st

st.title("Hello AI")
st.write("Ask one question and Claude will answer it.")

question = st.text_input("Your question", max_chars=500)

if st.button("Ask Claude"):
    if not question.strip():
        st.warning("Type a question first.")
    elif "ANTHROPIC_API_KEY" not in st.secrets:
        st.error("No API key found. Check your secrets.toml file.")
    else:
        client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
        try:
            with st.spinner("Thinking..."):
                reply = client.messages.create(
                    model="claude-haiku-5-5",
                    max_tokens=2000,
                    messages=[{"role": "user", "content": question}],
                )
            answer = "".join(b.text for b in reply.content if b.type == "text")
            st.write(answer or "Claude sent an empty answer. Please try again.")
        except anthropic.AuthenticationError:
            st.error("The API key was not accepted. Check that you pasted all of it.")
        except anthropic.APIStatusError as error:
            st.error(f"Claude returned an error: {error.message}")
        except anthropic.APIConnectionError:
            st.error("Could not reach Claude. Check your internet and try again.")