import requests
import os
from urllib.parse import urlparse

# Set to save urls
downloaded_urls = set()

def download_image(user_url):
        global downloaded_urls

        if user_url in downloaded_urls:
                print(f"Image already downloaded", {user_url})
                return

        try:
          #   Fetch the image
          response = requests.get(user_url, timeout=15)
          response.raise_for_status()   

          # Check content type header
          content_type = response.headers.get('Content-Type', '')
          if not content_type.startswith('image/'):
                  print(f"URL does not point to an image:", {user_url})
                  return
          
          # Check content length header
          content_length = int(response.headers.get('Content-Length', 0))
          if content_length > 5 * 1024 *1024: # 5mb limit
                  print(f"Image is too large (>5MB):", {user_url})

           # Extra filename from URL 
          parsed_url = urlparse(user_url)
          filename = os.path.basename(parsed_url.path)

          if not filename:
                              filename = 'downloaded_image.jpg'

          # Save the image
          filepath = os.path.join("Fetched_Images", filename)

          with open(filepath, "wb") as f:
                              f.write(response.content)

          print(f"Image saved as {filepath}")
          print(f"Image fetched successfully!")

        except requests.exceptions.RequestException as e:
                    print(f"Connection error: {e}")
        except Exception as e:
                    print(f"An error occured: {e}") 

def main():
                    # Get multiple URLs from the user
                    user_urls_str = input("Enter image URLs seperated bt commas: ")
                    urls = [url.strip() for url in user_urls_str.split(',')]

                    # Create dir if it doesn't exist
                    os.makedirs("Fetched_Images", exist_ok=True)

                    # Loop through and download each image
                    for url in urls:
                            if url:
                                    try:
                                            download_image(url)
                                    except Exception as e:
                                            print(f"Failed to download: {e}")
                    
if __name__ == "__main__":
          main()