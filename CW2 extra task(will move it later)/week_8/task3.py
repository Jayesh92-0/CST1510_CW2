import requests 

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url, params={"userId": 1 }, timeout= 10)
posts = response.json()

print(f"user 1 has {len(posts)} posts:\n")
for number, post in enumerate(posts, start = 1):
    print(f"{number:>2}. {post['title']}")
