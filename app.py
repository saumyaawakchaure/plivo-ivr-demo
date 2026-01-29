from flask import Flask, request
import plivo


app = Flask(__name__)


# Your Plivo credentials
AUTH_ID = 'YOUR_AUTH_ID'
AUTH_TOKEN = 'YOUR_AUTH_TOKEN'
PLIVO_NUMBER = '+YOUR_PLIVO_NUMBER'
ASSOCIATE_NUMBER = '+YOUR_ASSOCIATE_NUMBER'


client = plivo.RestClient(AUTH_ID, AUTH_TOKEN)


# Store language per call
call_languages = {}


@app.route('/trigger_call', methods=['POST', 'GET'])
def trigger_call():
    if request.method == 'GET':
        return '''
        <html><body>
            <h1>Plivo IVR Demo - InspireWorks</h1>
            <form method="POST">
                <label>Phone Number:</label><br>
                <input type="tel" name="phone_number" value="+918031274121" required style="padding: 10px; margin: 10px 0; width: 300px;">
                <br>
                <button type="submit" style="padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer;">Make Call</button>
            </form>
        </body></html>
        '''
    
    target_number = request.form.get('phone_number') or request.json.get('phone_number')
    
    try:
        response = client.calls.create(
            from_=PLIVO_NUMBER,
            to_=target_number,
            answer_url='https://nonmetallurgically-mustier-henrietta.ngrok-free.dev/language_menu',
            answer_method='POST'
        )
        return '''
        <html><body>
        <h1>✅ Success!</h1>
        <p>Call initiated successfully to the number!</p>
        <p>You should receive a call in 5-10 seconds.</p>
        <a href="/trigger_call">Make Another Call</a>
        </body></html>
        '''
    except Exception as e:
        return {'status': 'error', 'message': str(e)}, 400


@app.route('/language_menu', methods=['POST'])
def language_menu():
    xml_response = """<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <GetInput action="https://nonmetallurgically-mustier-henrietta.ngrok-free.dev/action_menu" 
                  method="POST" 
                  numDigits="1" 
                  timeout="10"
                  validDigits="12"
                  redirect="true">
            <Speak voice="WOMAN">Welcome to Inspire Works demo. Press 1 for English. Press 2 for Spanish.</Speak>
        </GetInput>
        <Speak voice="WOMAN">No input received. Goodbye.</Speak>
    </Response>
    """
    return xml_response, 200, {'Content-Type': 'application/xml'}


@app.route('/action_menu', methods=['POST'])
def action_menu():
    digit = request.form.get('Digits')
    call_uuid = request.form.get('CallUUID')
    call_languages[call_uuid] = digit
    
    if digit == '1':
        message = "You selected English. Press 1 to play a short audio message. Press 2 to connect to a live associate."
    elif digit == '2':
        message = "Seleccionaste español. Presiona 1 para reproducir un mensaje de audio. Presiona 2 para conectarte con un asociado."
    else:
        message = "Invalid selection. Goodbye."
    
    xml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <GetInput action="https://nonmetallurgically-mustier-henrietta.ngrok-free.dev/final_action" 
                  method="POST" 
                  numDigits="1" 
                  timeout="10"
                  validDigits="12"
                  redirect="true">
            <Speak voice="WOMAN">{message}</Speak>
        </GetInput>
        <Speak voice="WOMAN">No input received. Goodbye.</Speak>
    </Response>
    """
    return xml_response, 200, {'Content-Type': 'application/xml'}


@app.route('/final_action', methods=['POST'])
def final_action():
    digit = request.form.get('Digits')
    call_uuid = request.form.get('CallUUID')
    language = call_languages.get(call_uuid, '1')
    
    if digit == '1':  # Play audio
        if language == '1':  # English
            intro = "Playing your audio message now."
            outro = "Thank you for calling. I hope you are having a great day. Goodbye."
        else:  # Spanish
            intro = "Reproduciendo tu mensaje de audio ahora."
            outro = "Gracias por llamar. Espero que tengas un gran día. Adiós."
        
        xml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Speak voice="WOMAN">{intro}</Speak>
            <Play>https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3</Play>
            <Speak voice="WOMAN">{outro}</Speak>
        </Response>
        """
    elif digit == '2':  # Connect to associate
        if language == '1':  # English
            connect_msg = "Connecting you to a live associate. Please hold."
            unavailable_msg = "The associate is not available at this time. Goodbye."
        else:  # Spanish
            connect_msg = "Conectándote con un asociado. Por favor espera."
            unavailable_msg = "El asociado no está disponible en este momento. Adiós."
        
        xml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Speak voice="WOMAN">{connect_msg}</Speak>
            <Dial timeout="30" callerId="{PLIVO_NUMBER}">
                <Number>{ASSOCIATE_NUMBER}</Number>
            </Dial>
            <Speak voice="WOMAN">{unavailable_msg}</Speak>
        </Response>
        """
    else:
        xml_response = """<?xml version="1.0" encoding="UTF-8"?>
        <Response>
            <Speak voice="WOMAN">Invalid input. Goodbye.</Speak>
        </Response>
        """
    
    if call_uuid in call_languages:
        del call_languages[call_uuid]
    
    return xml_response, 200, {'Content-Type': 'application/xml'}


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Plivo IVR Server Starting...")
    print("="*50)
    print(f"📞 Using Plivo Number: {PLIVO_NUMBER}")
    print(f"🌐 Server running at: http://localhost:5000")
    print(f"🎯 Test UI at: http://localhost:5000/trigger_call")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)


