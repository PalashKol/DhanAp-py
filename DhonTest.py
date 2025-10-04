import requests

url = "https://api.dhan.co/v2/holdings"

#access-token is temporary you need to change it
headers = {
    "Content-Type": "application/json",
    "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzU5NjA1OTMzLCJpYXQiOjE3NTk1MTk1MzMsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTAwNDUyMjA0In0.dKNtg3HxnMOXIqqg0q0kBDZEyUtQ0xAep6NYt5SddFUMNpsF9AfwsWG9bF40w8lUlop49iQ-Ydd0eF-yUcWO7Q"
}

response = requests.get(url, headers=headers)
print(response.json())
