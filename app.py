import numpy as np
from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)
model = pickle.load(open(r'C:\Users\temp\Desktop\desktop\gee\geekl\salespredict.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    critic_rating = float(request.form['name'])  # Use 'name' as the key to retrieve critical_rating
    is_action = request.form['action']
    action = 1 if (is_action == 'Yes') else 0

    is_exclusive = request.form['exclusive']
    exclusive = 1 if (is_exclusive == 'Yes') else 0

    is_portable = request.form['portable']
    portable = 1 if (is_portable == 'Yes') else 0

    is_role_playing = request.form['play']
    role_playing = 1 if (is_role_playing == 'Yes') else 0

    is_sequel = request.form['seqel']
    sequel = 1 if (is_sequel == 'Yes') else 0

    is_sports = request.form['sports']
    sports = 1 if (is_sports == 'Yes') else 0

    suitable_for_kids = request.form['kids']
    kids_friendly = 1 if (suitable_for_kids == 'Yes') else 0

    unit_price = float(request.form['name'])  # Use 'name' as the key to retrieve unit_price
    
    features = [[critic_rating, action, exclusive, portable, role_playing, sequel, sports, kids_friendly, unit_price]]

    prediction = model.predict(features)
    output = round(prediction[0], 2)
    
    return render_template('index.html', prediction_text=output)

if __name__ == "__main__":
    app.run(debug=True)
