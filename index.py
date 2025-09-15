# image_fetcher.py
# A script inspired by the Ubuntu philosophy: "I am because we are."
# It connects to the global community (the web) to fetch and share resources.

import os
import requests
from urllib.parse import urlparse

# --- The Wisdom of Ubuntu ---
# Community: We connect to the web to access shared images.
# Respect: We handle connection errors gracefully, respecting the host and our own program.
# Sharing: We organize downloaded images neatly in a dedicated folder.
# Practicality: This is a useful tool for collecting resources.

def download_image(url, directory):
    """
    Downloads an image from a given URL and saves it to a specified directory.
    
    Args:
        url (str): The URL of the image to download.
        directory (str): The directory where the image will be saved.
    """
    print(f"\nAttempting to download from: {url}")
    
    try:
        # Use a timeout to prevent the program from hanging indefinitely
        response = requests.get(url, stream=True, timeout=10)
        
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()

        # --- Challenge Question 4: Check Important Headers ---
        # Before downloading, check if the content is actually an image.
        content_type = response.headers.get('content-type')
        if not content_type or not content_type.startswith('image/'):
            print(f"❌ Error: The URL does not point to an image. Content-Type: {content_type}")
            return

        # Extract filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            # If no filename is in the URL, create one from the content-type
            ext = content_type.split('/')[-1]
            filename = f"image_{hash(url)}.{ext}"

        save_path = os.path.join(directory, filename)

        # --- Challenge Question 3: Prevent Duplicate Downloads ---
        if os.path.exists(save_path):
            print(f"🟡 Skipping: '{filename}' already exists in the directory.")
            return

        # Download the image in chunks
        print(f"Downloading '{filename}'...")
        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"✅ Success! Image saved to '{save_path}'")

    except requests.exceptions.HTTPError as errh:
        print(f"❌ HTTP Error: Could not download image. Status code: {errh.response.status_code}")
    except requests.exceptions.ConnectionError as errc:
        print(f"❌ Connection Error: Could not connect to the server. Check your internet connection or the URL.")
    except requests.exceptions.Timeout as errt:
        print(f"❌ Timeout Error: The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"❌ An unexpected error occurred: {err}")

def main():
    """
    Main function to run the image fetcher program.
    """
    # Define the directory to store images
    image_directory = "Fetched_Images"
    
    # Create the directory using os.makedirs() with exist_ok=True
    # This is robust and doesn't raise an error if the directory already exists.
    os.makedirs(image_directory, exist_ok=True)
    print(f"Image directory '{image_directory}' is ready.")
    
    print("\n--- Ubuntu Image Fetcher ---")
    print("Enter image URLs one by one. Type 'done' or 'exit' when you are finished.")

    # --- Challenge Question 1: Handle Multiple URLs ---
    while True:
        user_url = input("Enter image URL > ").strip()
        
        if user_url.lower() in ['done', 'exit']:
            print("\nThank you for using the Ubuntu Image Fetcher! 👋")
            break
        
        if not user_url:
            continue
            
        download_image(user_url, image_directory)

if __name__ == "__main__":
    main()