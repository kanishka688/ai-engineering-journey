import requests

url = "https://api.github.com"

response = requests.get(url)

print("Status code:", response.status_code)
print(response.json())