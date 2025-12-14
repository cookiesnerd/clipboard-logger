import pyperclip
import time
from datetime import datetime
import os
from pathlib import Path

# Configuration
LOG_FILENAME = "copies.txt"
polling_interval = 0.5

last_copied_text = ""

# --- Function to setup and get the log file path ---
def get_log_file_path():
    # 1. Get the absolute path to the directory containing the running script (e.g., C:\Users\YourName\Desktop\MyProject\release)
    # The .resolve() makes the path absolute and handles different OS quirks reliably.
    script_dir = Path(os.path.dirname(os.path.abspath(__file__))).resolve()
    
    # 2. Go UP ONE LEVEL to the root of the 'clipboard-log' or 'MyProject' folder 
    # (e.g., C:\Users\YourName\Desktop\MyProject\)
    # This assumes the script is directly inside the 'release' folder.
    log_folder_path = script_dir.parent 
    
    # 3. Define the full path to the log file (e.g., ...\MyProject\copies.txt)
    # This places the log file right next to the 'release' folder.
    log_file_path = log_folder_path / LOG_FILENAME
    
    # 4. Ensure the log folder exists (This is the parent of the file, which is usually the project root)
    log_folder_path.mkdir(exist_ok=True)
    
    return str(log_file_path) # Return as a string for clean printing

# --- Function to write the entry to the log file ---
def log_copy(text, log_path):
    # log_path is now passed directly from the main loop
    
    # Format the current date and time: YYYY-MM-DD HH:MM
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # Create the log entry string: (copied text) : YYYY-MM-DD HH:MM
    log_entry = f"\n{text} : {timestamp}\n"
    
    try:
        # Open the file in append mode ('a') and write the entry
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(log_entry)
            
    except Exception as e:
        # If an error happens, we MUST print it to see the issue
        print(f"\n[ERROR] Could not save to log file: {e}")

# --- Main Logger Loop ---
def clipboard_logger():
    global last_copied_text
    
    # 1. Calculate the log path ONCE before the loop starts
    try:
        log_path_full = get_log_file_path()
    except Exception as e:
        print(f"\n[CRITICAL ERROR] Failed to determine log path. Details: {e}")
        return
        
    # User Interface
    print("--- Clipboard Logger Started ---")
    print("Copy new text to see it appear here.")
    print("Press **Ctrl+C** to stop the logger.")
    print(f"Log file location: **{log_path_full}**") # Correctly prints the path string
    print("You can view past copies by opening the log file.")

    try:
        while True:
            current_clipboard_content = pyperclip.paste()

            if current_clipboard_content != last_copied_text:
                
                # 1. Print to Terminal (HH:MM format)
                terminal_timestamp = datetime.now().strftime("%H:%M")
                print(f"{current_clipboard_content} : {terminal_timestamp}")
                
                # 2. Log to File (YYYY-MM-DD HH:MM format)
                # Pass the pre-calculated path to the log function
                log_copy(current_clipboard_content, log_path_full)

                last_copied_text = current_clipboard_content

            time.sleep(polling_interval)

    except KeyboardInterrupt:
        print("\n--- Clipboard Logger Stopped ---")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    clipboard_logger()