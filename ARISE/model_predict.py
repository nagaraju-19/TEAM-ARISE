import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model("model/plant_model.h5")

classes = [
"Tomato Late Blight",
"Potato Early Blight",
"Grape Black Rot",
"Apple Scab"
]

def predict_image(path):

    img = Image.open(path)
    img = img.resize((224,224))

    img = np.array(img)/255.0
    img = np.expand_dims(img,axis=0)

    prediction = model.predict(img)

    class_index = np.argmax(prediction)

    return classes[class_index]