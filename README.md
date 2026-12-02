# Weighted-Select_Microservice
requires flask

response = requests.post("http://localhost:5189/random/weighted", json={
    "items": data,
    "weights": weights
    })