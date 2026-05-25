import ollama

from retriever import search_meetings

# =========================
# RAG QUESTION ANSWERING
# =========================

def ask_meeting_question(query):

    try:

        # =========================
        # SEARCH RELEVANT CONTEXT
        # =========================

        results = search_meetings(query)

        # SAFELY GET DOCUMENTS
        documents = results.get(
            "documents",
            [[]]
        )[0]

        # =========================
        # NO CONTEXT FOUND
        # =========================

        if not documents:

            return (
                "No relevant meeting context found "
                "for this query."
            )

        # =========================
        # CREATE CONTEXT
        # =========================

        context = "\n".join(documents)

        print("\n Retrieved Context:\n")

        print(context)

        # =========================
        # PROMPT ENGINEERING
        # =========================

        prompt = f"""
You are an AI Meeting Assistant.

Your job is to answer questions ONLY
from the retrieved meeting context.

Do NOT make up information.
Do NOT hallucinate.
If answer is unavailable in context,
say:
"Information not found in meeting history."

=========================
MEETING CONTEXT
=========================

{context}

=========================
USER QUESTION
=========================

{query}

=========================
ANSWER
=========================
"""

        # =========================
        # LLM RESPONSE
        # =========================

        response = ollama.chat(
            model="llama3",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response["message"]["content"]

        print("\n AI ANSWER:\n")

        print(answer)

        return answer

    except Exception as e:

        print(" RAG Processing Error:", str(e))

        return (
            f"Error generating response: {str(e)}"
        )