import requests

def dadJoke():
    url = "https://icanhazdadjoke.com/j/R7UfaahVfFd"

    headers = {"Accept": "application/json"}

    response = requests.get(url, headers=headers)

    joke = response.json()

    return joke


if __name__ == "__main__":
    print(f"\n{dadJoke()['joke']}\n")