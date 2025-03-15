import instaloader
import json
import pyperclip
from pynput import keyboard
import os
import time
from datetime import datetime
import pyautogui

def save_to_json(data, filename='reel_info.json'):
    try:
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                existing_data = json.load(f)
        else:
            existing_data = []

        existing_data.append(data)

        with open(filename, 'w') as f:
            json.dump(existing_data, f, indent=4)
        print("Data saved to JSON")
    except Exception as e:
        print(f"Error saving to JSON: {e}")

def save_screenshot(url):
    try:
        # Create a folder with the current date
        date_folder = datetime.now().strftime('%d-%m-%Y')
        if not os.path.exists(date_folder):
            os.makedirs(date_folder)
            print(f"Created folder: {date_folder}")  # Debugging line
        
        # Take a screenshot
        screenshot = pyautogui.screenshot()
        
        # Sanitize the filename by replacing special characters with underscores
        sanitized_url = url.replace("https://", "").replace("/", "_").replace(":", "_").replace("?", "_").replace("=", "_")
        
        # Add timestamp and date to the filename
        timestamp = datetime.now().strftime('%H-%M-%S')
        date = datetime.now().strftime('%d-%m-%Y')
        
        # Save the screenshot with the sanitized URL, date, and timestamp as the filename
        filename = os.path.join(date_folder, f"{sanitized_url}_[{date}]_[{timestamp}].png")
        screenshot.save(filename)
        print(f"Screenshot saved as {filename}")
        return filename
    except Exception as e:
        print(f"Error saving screenshot: {e}")
        return None

def copy_url_from_address_bar():
    try:
        # Simulate pressing Ctrl+L to focus the address bar and Ctrl+C to copy the URL
        pyautogui.hotkey('ctrl', 'l')
        time.sleep(0.5)  # Wait for the address bar to be focused
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.5)  # Wait for the URL to be copied to the clipboard
    except Exception as e:
        print(f"Error copying URL from address bar: {e}")

def extract_username_from_url(url, loader):
    try:
        post = instaloader.Post.from_shortcode(loader.context, url.split("/")[-2])
        return post.owner_username
    except Exception as e:
        print(f"Error extracting username from URL: {e}")
        return None

def copy_from_browser(loader):
    try:
        copy_url_from_address_bar()
        clipboard_content = pyperclip.paste()
        print(f"URL from browser: {clipboard_content}")  # Debugging line
        if clipboard_content and "instagram.com" in clipboard_content:
            username = None
            parts = clipboard_content.split("/")
            if len(parts) > 3 and parts[3] != "reels":
                username = parts[3]
            else:
                username = extract_username_from_url(clipboard_content, loader)
            
            if username:
                print(f"Extracted username: {username}")  # Debugging line
                save_screenshot(clipboard_content)  # Take and save the screenshot first
                
                # Save URL and username to JSON file
                data = {
                    'url': clipboard_content,
                    'username': username
                }
                save_to_json(data, 'Instagram_URL_UserName_info.json')
            else:
                print("Failed to extract username from URL.")
        else:
            print("URL does not contain a valid Instagram URL.")
    except Exception as e:
        print(f"Error processing browser content: {e}")

def on_press(key, loader):
    try:
        if key == keyboard.Key.print_screen:
            copy_from_browser(loader)
    except AttributeError as e:
        print(f"Error handling key press: {e}")

def listen_for_key(loader):
    try:
        with keyboard.Listener(on_press=lambda key: on_press(key, loader)) as listener:
            listener.join()
    except Exception as e:
        print(f"Error listening for key press: {e}")

def main():
    try:
        print("Instagram Reel Extractor is running. Press 'Print Screen' to extract reel info and take a screenshot.")
        
        # Create an instance of Instaloader
        loader = instaloader.Instaloader()
        
        listen_for_key(loader)
    except Exception as e:
        print(f"Error in main function: {e}")

if __name__ == "__main__":
    main()
