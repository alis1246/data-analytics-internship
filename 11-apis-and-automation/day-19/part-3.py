import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

HEADERS = {
    "Accept": "application/json"
}

try:
    # 1. Retrieve all posts
    response = requests.get(f"{BASE_URL}/posts", headers=HEADERS, timeout=15    )

    response.raise_for_status()

    posts = response.json()

    print("Total Posts:", len(posts))

    # 2. Display the first post
    print("\nFirst Post:")
    print(posts[0])

    # 3. Retrieve posts belonging to User 1
    filtered_response = requests.get(f"{BASE_URL}/posts", params={"userId": 1},
        headers=HEADERS,
        timeout=15
    )

    filtered_response.raise_for_status()

    filtered_posts = filtered_response.json()

    print("\nPosts by User 1:", len(filtered_posts))

    # 4. Inspect response information
    print("\nResponse Information:")
    print("Status:", response.status_code)
    print("URL:", response.url)
    print("Content Type:", response.headers.get("Content-Type"))
    print("Response Time:", response.elapsed.total_seconds())

    # 5. Create a new post
    new_post = {
        "title": "Learning Python Requests",
        "body": "Practicing API integration",
        "userId": 1
    }

    post_response = requests.post(
        f"{BASE_URL}/posts",
        json=new_post,
        headers=HEADERS,
        timeout=15
    )

    post_response.raise_for_status()

    print("\nCreated Post:")
    print(post_response.json())

    # 6. Partially update a post
    updated_data = {
        "title": "Updated API Learning Post"
    }

    patch_response = requests.patch(f"{BASE_URL}/posts/1", json=updated_data,
        headers=HEADERS,
        timeout=15
    )

    patch_response.raise_for_status()

    print("\nUpdated Post:")
    print(patch_response.json())

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Connection failed. Check your internet.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)

# Independent challenge
# Use the JSONPlaceholder comments endpoint:
# https://jsonplaceholder.typicode.com/comments
# Your program should:
# 1. Retrieve all comments.
# 2. Display the total number of comments.
# 3. Retrieve comments belonging to post ID 1 using query parameters.
# 4. Display the name, email and comment body for those comments.
# 5. Display the response status code and content type.
# 6. Handle HTTP errors, connection errors and timeouts.

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

HEADERS = {
    "Accept": "application/json"
}

try:
    # 1. Retrieve all comments
    response = requests.get(f"{BASE_URL}/comments", headers=HEADERS, timeout=15    )

    response.raise_for_status()

    comments = response.json()

    print("Total Comments:", len(comments))

    # 2. Retrieve comments for Post 1
    filtered_response = requests.get(f"{BASE_URL}/comments", params={"postId": 1},
        headers=HEADERS,
        timeout=15
    )

    filtered_response.raise_for_status()

    post_comments = filtered_response.json()

    print("\nComments for Post 1:")

    # 3. Display comment information
    for comment in post_comments:
        print("\nName:", comment["name"])
        print("Email:", comment["email"])
        print("Comment:", comment["body"])

    # 4. Display response information
    print("\nResponse Information:")
    print("Status Code:", filtered_response.status_code)

    print("Content Type:",filtered_response.headers.get("Content-Type")    )

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Unable to connect to the API.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)


