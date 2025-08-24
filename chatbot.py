from openai import OpenAI
from flask import Flask, render_template, request
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

conversation = [{'role': 'system', 'content': 'You are a helpful assistant.'}]

def get_response(message):
    conversation.append({'role': 'user', 'content': message})
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=conversation,
    )
    reply = response.choices[0].message.content
    conversation.append({'role': 'assistant', 'content': reply})
    return reply

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('chatbot.html')

@app.route('/ask', methods=['POST']) 
def ask():
    message = request.form['message']
    response = get_response(message)
    return response

if __name__ == '__main__':
    app.run()
    