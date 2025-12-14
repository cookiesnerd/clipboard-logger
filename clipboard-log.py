import pyperclip
import time
from datetime import datetime

#default start var
last_copied_test = " "
#checks the clipboard every second
polling_interval = 1

#main loop
def clipboard_logger():
    #default start var
    last_copied_test = " "
    #checks the clipboard every second
    polling_interval = 1
    print("--- Clipboard Logger Started ---")
    print("Copy new text to see it appear here.")
    print("Press Ctrl+C to stop the logger.")

    try:
        while True:
            #get the current clipboard
            current_clipboard_text = pyperclip.paste()

            #if the content has changed since last check
            if current_clipboard_text != last_copied_test:
                #get the timestamp 
                timestamp = datetime.now().strftime("%H:%M")

                #print the copied text 
                print(f"{current_clipboard_text} :{timestamp}")

                #update the last copied
                last_copied_test = current_clipboard_text

            #wait for the polling interval to check again 
            time.sleep(polling_interval)
    except KeyboardInterrupt:
        #stops when user uses Ctrl+C to stop
        print("\n--- Clipboard Logger Stopped ---")
    except Exception as e:
        #if the script got sthm it didnt expect
        print(f"\nAn error occurred: {e}")
if __name__ == "__main__":
    clipboard_logger()