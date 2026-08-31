import requests

username = input("Enter GitHub username: ")

url = f"https://api.github.com/users/{username}"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    print("\nGitHub Profile")
    print("--------------")
    print("Name:", data.get("name"))
    print("Username:", data.get("login"))
    print("Public Repos:", data.get("public_repos"))
    print("Followers:", data.get("followers"))
    print("Following:", data.get("following"))

except requests.exceptions.RequestException as error:
    print("Something went wrong:", error)