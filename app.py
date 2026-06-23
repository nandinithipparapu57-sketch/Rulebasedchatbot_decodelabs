from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    message = request.json["message"].lower()

    if message in ["hi", "hello", "hey"]:
        reply = "Hello! How can I help you?"

    elif "name" in message:
        reply = "My name is RuleBot."

    elif "college" in message:
        reply = "I can provide college information."

    elif "course" in message:
        reply = "Available courses are CSE, ECE, EEE and Mechanical."

    elif message == "bye":
        reply = "Goodbye! Have a nice day."

    else:
        reply = "Sorry, I don't understand."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)