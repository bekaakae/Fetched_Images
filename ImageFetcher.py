import requests
import os
import hashlib
from datetime import datetime

def main():
    print("Welcome to the Ubuntu Image Fetcher!")
    print("A simple tool to download images from the web\n")
    
    # Get URLs from user
    print("Enter the image URLs you want to download.")
    print("You can enter multiple URLs separated by commas:")
    urls_input = input("> ").strip()
    
    # Split the URLs by commas
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]
    
    if not urls:
        print("No URLs provided. Exiting.")
        return
    
    print(f"\nPreparing to download {len(urls)} images...")
    
    # Create folder for downloaded images
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Track successful downloads
    success_count = 0
    
    # Download each image
    for url in urls:
        print(f"\nTrying to download: {url}")
        
        try:
            # Set a timeout to avoid waiting too long
            response = requests.get(url, timeout=15)
            
            # Check if the request was successful
            if response.status_code != 200:
                print(f"Failed to download: Server returned error {response.status_code}")
                continue
                
            # Check if this is an image
            content_type = response.headers.get('content-type', '')
            if not content_type.startswith('image/'):
                print("Warning: This doesn't seem to be an image file")
                answer = input("Do you still want to download it? (y/N): ").lower()
                if answer != 'y':
                    print("Skipping this file")
                    continue
            
            # Check file size (limit to 10MB)
            content_size = len(response.content)
            if content_size > 10 * 1024 * 1024:  # 10MB limit
                print("File is too large (over 10MB). Skipping.")
                continue
                
            # Create a unique filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Try to get the correct file extension
            if 'jpeg' in content_type or 'jpg' in content_type:
                extension = '.jpg'
            elif 'png' in content_type:
                extension = '.png'
            elif 'gif' in content_type:
                extension = '.gif'
            else:
                extension = '.img'  # Default extension
                
            filename = f"image_{timestamp}{extension}"
            filepath = os.path.join("Fetched_Images", filename)
            
            # Check for duplicate images by comparing content
            is_duplicate = False
            for existing_file in os.listdir("Fetched_Images"):
                existing_path = os.path.join("Fetched_Images", existing_file)
                if os.path.isfile(existing_path):
                    # Compare file sizes first (quick check)
                    if os.path.getsize(existing_path) == content_size:
                        # Compare content (more thorough check)
                        with open(existing_path, 'rb') as f:
                            existing_content = f.read()
                        if existing_content == response.content:
                            is_duplicate = True
                            print(f"Skipping duplicate of: {existing_file}")
                            break
            
            if is_duplicate:
                continue
                
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
                
            print(f"✓ Successfully downloaded: {filename}")
            success_count += 1
            
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
        except Exception as e:
            print(f"Error: {e}")
    
    # Summary
    print(f"\nDownload completed! {success_count} of {len(urls)} images downloaded successfully.")
    print("All images saved to the 'Fetched_Images' folder.")
    print("\nHappy downloading! 🐧")

if __name__ == "__main__":
    main()