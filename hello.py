import requests
tittle_input = input("enter your title! ")
message_input = input("enter your meesage! ")
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": tittle_input,
    "body": message_input,
    "userid": 1
}
try:
    response = requests.post(url,json=data, timeout=15)
    response.raise_for_status()
    print("status code:", response.status_code)
    result = response.json()
    print("Post ID", result["id"])
    print("Title:", result["title"])
except requests.exceptions.RequestException as error:
    print ("API Error:", error)




