"""TASK 1 - First api request"""

import requests
url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout = 10)

print("Status code: ", response.status_code)

post = response.json()
print("Title: ", post["title"])
    
