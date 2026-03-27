import requests

url='https://localhost:5000/predict_api'
r=requests.post(url,json={'crtical_rating':4.0 ,'is_action':'Yes', 'is_exclusive':'No', 'is_portable':'No', 'is_role_playing':'Yes', 'is_sequel':'Yes', 'suitable_for_kids':'Yes', 'is_sports':'No', 'unit_price':59.99})

print(r.json())
