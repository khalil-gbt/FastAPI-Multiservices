import requests

data = {"name": "Test Product", "price": 99.99, "quantity": 10}
response = requests.post("http://localhost:8000/products", json=data)
print("Status:", response.status_code)
print("Response:", response.text)
