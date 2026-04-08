import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="PDF RAG Assistant", layout="wide")

st.title("📄 AI PDF Assistant (RAG + Qdrant)")
st.write("Upload PDFs and ask questions from your documents.")

# ------------------------
# Upload Section
# ------------------------
st.header("📤 Upload PDF")

uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

if uploaded_file is not None:
    if st.button("Process PDF"):
        with st.spinner("Uploading and processing..."):
            files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
            response = requests.post(f"{BACKEND_URL}/upload", files=files)

            if response.status_code == 200:
                st.success("✅ PDF processed successfully!")
                st.json(response.json())
            else:
                st.error("❌ Failed to process PDF")

# ------------------------
# Query Section
# ------------------------
st.header("💬 Ask Questions")

query = st.text_input("Enter your question")

top_k = st.slider("Number of retrieved chunks (top_k)", 1, 10, 3)

if st.button("Get Answer"):
    if query:
        with st.spinner("Thinking..."):
            params = {"query": query, "top_k": top_k}
            response = requests.get(f"{BACKEND_URL}/ask", params=params)

            if response.status_code == 200:
                data = response.json()

                st.subheader("📌 Answer")
                st.write(data["answer"])

                st.subheader("📚 Retrieved Context")
                for i, ctx in enumerate(data["retrieved_context"]):
                    st.markdown(f"**Chunk {i+1}:**")
                    st.write(ctx)
                    st.divider()

            else:
                st.error("❌ Error getting answer")