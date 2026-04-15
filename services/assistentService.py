from services.autenticationService import autentication_openai

cliente_openai = autentication_openai()

def assistent_question(question: str, shortextract: str):
    try:
        response = cliente_openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant, which will respond only based on the excerpt sent to you."},
                {"role": "user", "content": f"The question is {question} and the excerpt is {shortextract}"},
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return {"error": str(e)}