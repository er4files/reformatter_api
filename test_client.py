import requests

# URL API 
url = "http://127.0.0.1:5000/reformat"

# Data contoh
data = [
    {"id": 1, "name": "Alice", "category": "A", "sub_category": "X"},
    {"id": 2, "name": "Bob", "category": "B", "sub_category": "Y"},
    {"id": 3, "name": "Charlie", "category": "A", "sub_category": "X"},
    {"id": 4, "name": "David", "category": "B", "sub_category": "X"}
]

# Kirim request POST
response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response JSON:")
print(response.json())
