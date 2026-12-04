import requests
import random
from config import APIkey
from urllib.parse import quote

def generate_image(prompt, width, height, model, APIkey_):
    headers = {
        "Authorization": "Bearer %s " % APIkey_
    }
    params={
        "model": model,
        "width": width,
        "height": height,
        "seed": random.randint(0, 1000000)
    }
    base_url = 'https://gen.pollinations.ai/'
    url = f"{base_url}image/ %s /" % quote(prompt)
    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        with open("response.jpg", "wb") as file:
            file.write(response.content)
            print(f'Seed: {params["seed"]}')
        return response.status_code, response.content
    else:
        print(f"Error: {response.status_code}")
        return response.status_code, response.text

if __name__ == "__main__":
    generate_image("car", 8192, 8192, 'flux', APIkey)

