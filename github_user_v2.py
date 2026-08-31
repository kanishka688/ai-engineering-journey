import requests


def get_github_user(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()


def display_user(data):
    print("\nGitHub Profile")
    print("--------------")
    print("Name:", data.get("name"))
    print("Username:", data.get("login"))
    print("Public Repos:", data.get("public_repos"))
    print("Followers:", data.get("followers"))
    print("Following:", data.get("following"))


def main():
    username = input("Enter GitHub username: ")

    try:
        user_data = get_github_user(username)
        display_user(user_data)

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)


if __name__ == "__main__":
    main()