import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_and_save_image(url, download_dir="Fetched_Images", downloaded_hashes=set()):
    try:
        # Fetch the image with timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Check headers: Content-Type should indicate an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Create directory if it doesn’t exist
        os.makedirs(download_dir, exist_ok=True)

        # Generate hash to avoid duplicates
        file_content = response.content
        file_hash = hashlib.md5(file_content).hexdigest()
        if file_hash in downloaded_hashes:
            print(f"✗ Skipped duplicate: {filename}")
            return
        downloaded_hashes.add(file_hash)

        # Save image
        filepath = os.path.join(download_dir, filename)
        with open(filepath, "wb") as f:
            f.write(file_content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs separated by spaces
    urls = input("Please enter one or more image URLs (separated by space): ").split()
    
    downloaded_hashes = set()
    for url in urls:
        fetch_and_save_image(url, downloaded_hashes=downloaded_hashes)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
