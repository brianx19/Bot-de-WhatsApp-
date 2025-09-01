from flask import Flask, request, jsonify
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# Diccionario para guardar estado de conversación por número de usuario
user_state = {}

@app.route("/webhook", methods=["POST"])
def webhook():
    # Obtener datos del mensaje
    incoming_msg = request.values.get("Body", "").strip().lower()
    user_number = request.values.get("From", "")  # Número de WhatsApp del usuario
    resp = MessagingResponse()
    msg = resp.message()

    # Estado actual del usuario
    state = user_state.get(user_number, "start")

    # Flujo del bot
    if state == "start":
        if "hola" in incoming_msg or "buenas" in incoming_msg:
            msg.body(f"🎮 ¡Hola {user_number.split(':')[-1]}! Buenas tardes\n"
                     "Bienvenido a *RECARGAS PANAMÁ ONLINE 💎🇵🇦*, tu centro de confianza 💎\n\n"
                     "¿Querés hacer una compra?\n"
                     "Solo respondé con: *SI*\n\n"
                     "🕒 Nuestro horario de atención es de *8:00 AM* a *7:00 PM* 🌙")
            user_state[user_number] = "ask_purchase"
        else:
            msg.body("Escribí 'Hola' o 'Buenas' para iniciar la conversación.")
    
    elif state == "ask_purchase":
        if incoming_msg == "si":
            msg.body(
                "📢 *Precios Free Fire*\n\n"
                "✨ 100 + 10 bonus → $0.95\n"
                "✨ 310 + 31 bonus → $3.00\n"
                "✨ 520 + 52 bonus → $4.80\n"
                "✨ 1060 + 106 bonus → $9.00\n"
                "✨ 2180 + 218 bonus → $18.40\n"
                "✨ 5600 + 560 bonus → $41.00\n\n"
                "MEMBRESÍAS 💳\n"
                "💳 Tarjeta Semanal → $1.80\n"
                "💳 Tarjeta Mensual → $8.30\n\n"
                "🎮💎PASE BOOYAH → $2.30\n\n"
                "⚡ Recargamos directamente a tu ID en el juego.\n"
                "⏳ Tiempo de entrega estimado: 20 a 120 minutos.\n\n"
                "*PARA PAGAR ESCRIBE: 1*"
            )
            user_state[user_number] = "ask_payment"
        else:
            msg.body("Por favor escribí *SI* si querés ver los precios.")

    elif state == "ask_payment":
        if incoming_msg == "1":
            msg.body(
                "💰 Métodos de Pago 💰\n"
                "📲 Yappy: 6714-3310\n"
                "💳 Zinli: moreno1198.em@gmail.com\n"
                "🏧 Punto Pago: 6714-3310\n\n"
                "Horario de trabajo: 8 de la mañana hasta las 7 de la noche, si pagaste fuera de ese horario la haremos cuando abramos.\n\n"
                "*ENVIAR CAPTURE DE PAGO, ID DEL JUEGO Y CANTIDAD A RECARGAR*"
            )
            user_state[user_number] = "payment_done"
        else:
            msg.body("Por favor escribí *1* para ver los métodos de pago.")

    else:
        msg.body("Gracias por comunicarte con *RECARGAS PANAMÁ ONLINE 💎🇵🇦*.")

    return str(resp)

if __name__ == "__main__":
    app.run(debug=True)