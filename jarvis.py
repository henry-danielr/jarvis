from groq import Groq

cliente = Groq(api_key="TU_API_KEY_AQUI")

def preguntar(mensaje):
    respuesta = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Eres Jarvis, un asistente inteligente y útil."},
            {"role": "user", "content": mensaje}
        ]
    )
    return respuesta.choices[0].message.content

while True:
    pregunta = input("Tú: ")
    if pregunta.lower() == "salir":
        print("Jarvis: Hasta luego.")
        break
    respuesta = preguntar(pregunta)
    print("Jarvis: " + respuesta)