import requests

new_user = {
    "name": "Priya",
    "username": "priya123",
    "email": "priya@gmail.com"
}

response = requests.post('https://jsonplaceholder.typicode.com/users', json=new_user)
print(response.status_code)
print(response.json())