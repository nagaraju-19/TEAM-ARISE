from flask import Flask, render_template, request
import os
from model_predict import predict_image
from database import get_disease_info

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["image"]

    if file.filename == "":
        return render_template("error.html")

    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(path)

    disease = predict_image(path)

    info = get_disease_info(disease)

    if info:
        return render_template(
            "result.html",
            disease=info[1],
            crop=info[2],
            pesticide=info[3],
            description=info[4],
            image=path
        )
    else:
        return render_template("error.html")


if __name__ == "__main__":
    app.run(debug=True)