import requests
response = requests.post("http://localhost:8000/multiply", json={"a": "5", "b": 6})
print(response.json())  # Should print 30 if the API is running and inputs are valid

# use same request  to test API with invalid input
response = requests.post("http://localhost:8000/multiply", json={"a": "aaaa", "b": "bbbb"})
print(response.json())  # Should print an error message if the API is running and inputs are invalid