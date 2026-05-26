import requests

# The API endpoint
url = "http://localhost:3000/mensagem"

# A GET request to the API
response = requests.get(url)

# Print the response
print(response.json())
