from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- 1. The Home Page ---
@app.route('/')
def home():
    return render_template('index.html')

# --- 2. The Booking Confirmation Page ---
@app.route('/book/<service_name>')
def book_service(service_name):
    clean_name = service_name.replace('-', ' ')
    return f"""
    <div style="text-align: center; margin-top: 50px; font-family: sans-serif;">
        <h1 style="color: #385e44;">Booking Confirmed! 🎉</h1>
        <h2>Service: {clean_name}</h2>
        <p>Thank you for choosing Free Wheels. We will see you soon!</p>
        <br><br>
        <a href="/" style="padding: 10px 20px; background-color: #385e44; color: white; text-decoration: none; border-radius: 5px;">Return to Home</a>
    </div>
    """

# --- 3. The Chatbot Brain ---
def get_bot_response(message):
    message = message.lower()
    
    if "basic" in message or "cleaning" in message:
        return "Our Basic Cleaning service costs Rs 500."
    elif "power" in message or "powerclean" in message:
        return "The Power Clean service is Rs 800 and gives your car a deep wash!"
    elif "wheel" in message or "balance" in message:
        return "Wheel Balancing is available for Rs 500."
    elif "tyre" in message or "tire" in message or "change" in message:
        return "We can do a Tyre Change for Rs 100."
    elif "hello" in message or "hi" in message:
        return "Hi! I'm the Free Wheels assistant. Ask me about our cleaning, power clean, wheel balancing, or tyre change services."
    else:
        return "I can help with pricing for Basic Cleaning, Power Clean, Wheel Balancing, and Tyre Changes. What do you need?"

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    bot_reply = get_bot_response(user_input)
    return jsonify({"response": bot_reply})

if __name__ == '__main__':
    app.run(debug=True)