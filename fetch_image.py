import os
import requests
from urllib.parse import urlparse
import uuid

def get_image_filename(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or '.' not in filename:
        # If no filename or no extension, generate one
        filename = f'image_{uuid.uuid4().hex}.jpg'
    return filename

def main():
    url = input("Enter the image URL: ").strip()
    # Create the directory if it does not exist
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        filename = get_image_filename(url)
        filepath = os.path.join(directory, filename)

        with open(filepath, "wb") as f:
            f.write(response.content)
        print(f"Image successfully saved to {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Failed to connect. Please check your network or the image URL.")
    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()