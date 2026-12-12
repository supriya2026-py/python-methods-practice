import requests

data = {
    "title": "My First Post",
    "body": "Hello, I am learning API!",
    "userId": 1
}

response = requests.post('https://jsonplaceholder.typicode.com/posts', json=data)

print("Status:", response.status_code)
print(response.json())