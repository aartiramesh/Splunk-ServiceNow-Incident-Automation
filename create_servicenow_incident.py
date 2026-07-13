import requests
import json

url = "https://yourinstance.service-now.com/api/now/table/incident"

user = "admin"
password = "password"

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

payload = {
    "short_description": "Payment API - High HTTP 500 Errors",
    "description": "Splunk detected more than 20 HTTP 500 errors in the last 5 minutes.",
    "category": "Application",
    "subcategory": "API",
    "urgency": "2",
    "impact": "2",
    "assignment_group": "Application Production Support",
    "cmdb_ci": "Payment-Service"
}

response = requests.post(
    url,
    auth=(user, password),
    headers=headers,
    data=json.dumps(payload)
)

print(response.status_code)
print(response.text)
