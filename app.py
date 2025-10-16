from flask import Flask, render_template, request

# import requests
import os
from dotenv import load_dotenv
from boltiotai import openai

load_dotenv()

openai.api_key = os.getenv("API_KEY")


def generate_image(txt):
    response = openai.Images.create(
        prompt=txt, model="dall-e-3", size="1024x1024", n=1, response_format="url"
    )
    image_url = response["data"][0]["url"]
    return image_url


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    image_url = ""
    if request.method == "POST":
        prompt = request.form.get("prompt")
        image_url = generate_image(prompt)
    return render_template("index.html", image_url=image_url)


@app.route("/favicon.ico")
def favicon():
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
