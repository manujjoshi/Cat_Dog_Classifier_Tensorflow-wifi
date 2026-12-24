from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)

model = load_model('cat_dog_model.h5')

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER 

@app.route('/', methods = ['GET', 'POST'])
def index():
    prediction = None
    image_path = None

    if request.method == 'POST':
        file = request.files['image']
        print("File received:", file.filename)

        if file:
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(image_path) 

            img = image.load_img(image_path, target_size = (180,180))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis = 0)

            pred = model.predict(img_array)[0][0]
            prediction = "Dog" if pred > 0.5 else "Cat"
            print("Prediction Result: ", prediction)

    return render_template('index.html', prediction = prediction, image_path = image_path)

if __name__ == '__main__':
    ##app.run(debug = True)
    app.run(host='0.0.0.0', port=8000, debug=False)