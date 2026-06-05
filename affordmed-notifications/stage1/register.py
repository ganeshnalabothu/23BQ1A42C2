import requests

url = "http://4.224.186.213/evaluation-service/register"

payload = {
    "email": "ganeshnalabothu@gmail.com",
    "name": "nalabothu ganesh",
    "mobileNo": "8886141135",
    "githubUsername": "ganeshnalabothu",
    "rollNo": "23BQ1A42C2",
    "accessCode": "QQdEYy"
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())