import request
import os
from urllib.parse import urlparse

def download_image(url):
    """Downloads an image from a URL and saves it to the 'fetched_images' directory."""

    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

        os.makedirs("fetched_images", exist_ok=True)  # Create directory if it doesn't exist

        filename = os.path.join("fetched_images", os.path.basename(urlparse(url).path))

        with open(filename, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"Image downloaded successfully and saved as {filename}")

    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    image_url = input("Enter the URL of the image you want to download: ")
    download_image(image_url)