
# Chatbot informativo del ITLA
# Archivo principal del programa.

import unicodedata
from preguntas_itla import preguntas_respuestas


def normalizar(texto):
    """Convierte el texto a minúsculas y elimina las tildes."""
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        caracter for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )
    return texto


def buscar_respuesta(mensaje):
    """Busca una respuesta en la base de conocimientos."""

    mensaje = normalizar(mensaje)

    for elemento in preguntas_respuestas:
        for pregunta in elemento["preguntas"]:
            pregunta = normalizar(pregunta)

            if pregunta in mensaje or mensaje in pregunta:
                return elemento["respuesta"]

    return (
        "Lo siento, no tengo información sobre esa pregunta. "
        "Puedes preguntarme sobre el ITLA, sus carreras, admisiones, "
        "becas o servicios."
    )


def iniciar_chatbot():
    print("=" * 50)
    print("       CHATBOT INFORMATIVO DEL ITLA")
    print("=" * 50)
    print("¡Hola! Soy tu asistente virtual del ITLA.")
    print("Puedes preguntarme sobre la institución.")
    print("Escribe 'salir' para finalizar la conversación.")
    print("-" * 50)

    while True:
        mensaje = input("\nTú: ").strip()
        mensaje_normalizado = normalizar(mensaje)

        if mensaje_normalizado in ["salir", "adios", "hasta luego"]:
            print("Chatbot: ¡Gracias por conversar conmigo!")
            print("¡Hasta pronto!")
            break

        if not mensaje:
            print("Chatbot: Por favor, escribe una pregunta.")
            continue

        if mensaje_normalizado in ["hola", "buenos dias", "buenas tardes", "buenas noches"]:
            print("Chatbot: ¡Hola! ¿En qué puedo ayudarte sobre el ITLA?")
            continue

        respuesta = buscar_respuesta(mensaje)
        print("\nChatbot:", respuesta)


if __name__ == "__main__":
    iniciar_chatbot()
