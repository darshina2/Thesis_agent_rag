
from db import client, COLLECTION_NAME
from embedding import model
from google import genai
import os
from google.genai import types

def search(query, top_k=3):
    query_vector = model.encode(query).tolist()
    print(client.get_collection(COLLECTION_NAME))
    print("Vector length:", len(query_vector))
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,   # ✅ correct for your version
        limit=top_k
    )

    return [point.payload["text"] for point in results.points]


API_KEY = os.getenv("gemini_API_Key")
g_client = genai.Client(api_key=API_KEY)

# generation_config = {
#    "temperature": 0.4,
#     "top_p": 0.3,
#     "top_k": 10,
#     "max_output_tokens": 192,
#     "response_mime_type": "text/plain",
# }
# model = genai.GenerativeModel(
#         model_name="gemini-2.5-flash",
#         generation_config=generation_config,
#     )

def generate_answer(query, top_k=3):
    context = search(query, top_k)

    prompt = f"""
    Answer ONLY using the context below.

    Context:
    {context}

    Question: {query}
    """

    # response = model_gemini.generate_content(prompt)

    # return response.text, context

    try:
        chat_session = model.start_chat(history=[])
        # response = chat_session.send_message(prompt)
        response = g_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=types.Part.from_text(text='Why is the sky blue?'),
            config=types.GenerateContentConfig(
                temperature=0,
                top_p=0.95,
                top_k=20,
            ),
        )
        response_text = response.text.strip()
        return response_text
    except Exception as e:
        print(f"Error processing Gemini response: {e}")