from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

@app.route("/", methods=["GET", "POST"])
def home():

    ai_response = ""

    if request.method == "POST":

        symptoms = request.form["symptoms"]

        prompt = f"""
        Patient symptoms:
        {symptoms}

        Give:
        - possible causes
        - urgency level
        - recommendations
        - tell user to consult doctor
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        ai_response = response.text

    return render_template(
        "index.html",
        response=ai_response
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
