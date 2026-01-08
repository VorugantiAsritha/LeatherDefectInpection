from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
import os

from predict import predict_model

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    # Main page
    return render_template('index.html')


results=dict()
results.update({"Folding marks":"Folding marks are lines or indentations that appear on the surface of leather when it is folded or bent. These marks can be temporary or permanent depending on the type of leather, the extent of the fold, and how the leather was processed."})
results.update({"Grain off":"Grain off defective refers to damage or imperfections in the outer surface layer of leather, known as the grain. Common causes include scars, insect bites, or processing issues like scratches or chemical damage. These defects reduce the leather's appearance, durability, and value, limiting its use in premium products. Examples include scuffed, cracked, or loose grain. Solutions involve quality control, surface correction, or reclassifying the leather for lower-grade applications."})
results.update({"Growth marks":"Growth marks are natural lines or patterns on leather caused by the animal's growth. These marks form as the skin stretches over time and are more visible in older animals. They are not defects but natural characteristics that add uniqueness to the leather."})
results.update({"loose grains":"Loose grain in leather refers to a condition where the grain layer of the leather appears weak, uneven, or slightly detached from the underlying structure (the corium layer). This results in a wrinkled, spongy, or uneven texture on the surface. Loose grain is considered a flaw in leather and can affect its durability and appearance."})
results.update({"non defective":"non-defective leather refers to leather that is free from major imperfections, flaws, or damage that would impact its usability, appearance, or structural integrity. It meets the quality standards required for its intended purpose."})
results.update({"pinhole":"A *pinhole* is a tiny hole or pore found in materials like metal, leather, or coatings. It is usually caused by manufacturing defects, air bubbles, or improper processing. Pinholes can weaken the material, allow leaks, or affect the appearance and quality of the product."})


@app.route('/predict/', methods=['POST'])
def predict():
    if request.method == 'POST':
        f = request.files['file']
        print("in post")
        basepath = os.path.dirname(__file__)
        file_path = os.path.join(
            basepath, 'static\\images', secure_filename(f.filename))
        print("filepath:",file_path)
        f.save(file_path)
        print("after save")
        label=predict_model(file_path)
        print("before result")
        return render_template('pred.html',pred=results[label],f_name=f.filename)

    return None


if __name__ == '__main__':
    app.run(debug=True)

