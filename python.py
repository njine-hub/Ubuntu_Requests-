import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ")

    # Create directory if not exists
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Fetch image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # check for HTTP errors

        # Extract filename from URL or create a unique one
        path = urlparse(url).path
        filename = os.path.basename(path)
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Save image in binary mode
        file_path = os.path.join(folder, filename)
        with open(file_path, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f" Image saved successfully as {file_path}")

    except requests.exceptions.RequestException as e:
        print(f" Failed to fetch image: {e}")

if __name__ == "__main__":
    fetch_image()
