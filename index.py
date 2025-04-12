
from flask import Flask, request, render_template
import openai

app = Flask(__name__)

openai.api_key = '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'

@app.route("/", methods=["GET", "POST"])
def chatbot():
    if request.method == "POST":
        user_input = request.form["message"]
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[ 
                {"role": "user", "content": user_input}
            ]
        )
        bot_response = response.choices[0].message['content'].strip()
        return render_template("index.html", user_input=user_input, bot_response=bot_response)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
