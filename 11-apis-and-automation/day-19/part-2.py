import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Retrieve all posts
response = requests.get(f"{BASE_URL}/posts", timeout=15)

print("Status Code:", response.status_code)

if response.status_code == 200:
    posts = response.json()

    print("\nTotal Posts:", len(posts))
    print("\nFirst Post:")
    print(posts[0])

# 2. Retrieve a single post
single_response = requests.get(f"{BASE_URL}/posts/1", timeout=15)

if single_response.status_code == 200:
    print("\nSingle Post:")
    print(single_response.json())

# 3. Retrieve posts belonging to a user
filtered_response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=15)

if filtered_response.status_code == 200:
    user_posts = filtered_response.json()

    print("\nPosts by User 1:", len(user_posts))

# 4. Test a non-existent resource
error_response = requests.get(f"{BASE_URL}/posts/9999", timeout=15)

print("\nNon-existent Resource Status:", error_response.status_code)

# independent challenge
# Your task is to retrieve user information from the API instead of posts.
# Requirements:
# 1. Retrieve all users.
# 2. Display the total number of users.
# 3. Display the name, username and email of every user.
# 4. Retrieve the details of user ID 3.
# 5. Retrieve a non-existent user ID and inspect its status code.

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Retrieve all users
response = requests.get(f"{BASE_URL}/users", timeout=15)

if response.status_code == 200:
    users = response.json()

    print("Total Users:", len(users))

    # 2. Display user information
    print("\nAll Users:")

    for user in users:
        print(
            user["name"],
            "|",
            user["username"],
            "|",
            user["email"]
        )
else:
    print("Failed to retrieve users:", response.status_code)


# 3. Retrieve user ID 3
single_response = requests.get(f"{BASE_URL}/users/3", timeout=15)

if single_response.status_code == 200:
    user = single_response.json()

    print("\nUser ID 3:")
    print("Name:", user["name"])
    print("Username:", user["username"])
    print("Email:", user["email"])


# 4. Test a non-existent user
error_response = requests.get(f"{BASE_URL}/users/9999", timeout=15)

print("\nNon-existent User Status:", error_response.status_code)


