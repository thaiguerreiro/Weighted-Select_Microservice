# Weighted-Select_Microservice
requires flask

response = requests.post("http://localhost:5289/random/weighted", json={
    "items": data,
    "weights": weights
    })