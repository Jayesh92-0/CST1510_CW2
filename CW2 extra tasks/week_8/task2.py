"""TASK 2 - Parsing a Json List """

import requests

URL = "https://jsonplaceholder.typicode.com/users"

response = requests.get(URL, timeout= 10 )
users = response.json()

for user in users:
    print(f"{user['name']:<28} {user['email']}")

    
print(f"\nTotal Users: {len(users)}")
