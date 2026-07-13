from flask import Flask , render_template , request , jsonify
import requests

api_url='http://localhost:5005/webhooks/rest/webhook'

app=Flask(__name__)

@app.route('/')


def index():
    return render_template('index.html')


@app.route('/webhook', methods=['post'])

def webhook():
    user_message= request.json['message']
    print("user message" , user_message)
    rasa_response = requests.post('http://localhost:5005/webhooks/rest/webhook', json={'message': user_message})
    rasa_response_json=rasa_response.json()
    print("rasa respone:" ,rasa_response_json)
    bot_resonse=rasa_response_json[0]['text'] if rasa_response_json else 'sorry could not get response, try again '
    return jsonify({'response': bot_resonse})



if __name__ == "__main__":
    app.run(debug=True, port=3000)