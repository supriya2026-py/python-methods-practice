# Get data from https://api.github.com and print status code.

import requests

response = requests.get('https://api.github.com')
print(response.status_code)