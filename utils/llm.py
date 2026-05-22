import ollama

def generate_answer(query, context,history):
 
    prompt = f"""
 You are a document question answering assistant.

 STRICT RULES:

 1. Use ONLY information from CONTEXT.
 2. Do NOT use your own knowledge.
 3. Do NOT add extra information.
 4. If answer is not in context, say:
    I could not find that information in the document.
 5. Keep the answer concise.  

 
Conversation History:
{history}

CONTEXT:
{context}

QUESTION:
{query}

ANSWER:
"""
 # Debugging
    print("\n========== CONTEXT SENT TO LLM ==========")
    print(context)
    print("=========================================\n")

    response = ollama.chat(
        model="phi3:mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response['message']['content']