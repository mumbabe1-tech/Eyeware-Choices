# Import the 'stealth' version of the Chrome driver
import undetected_chromedriver as uc 
# Import time so we can tell the script to pause (human-like behavior)
import time 

print("(Testing browser launch...")

try:
    # STEP 1: Initialize the browser. 
    # to create a 'driver' object which is a remote control for Chrome.
    # It uses 'uc' to hide the fact that this is an automated script.
    driver = uc.Chrome()

    # STEP 2: Command the browser to go to a specific website.
    # The script will wait here until the page starts to load.
    driver.get("https://www.google.com")
    
    # STEP 3: Confirm success in the terminal so we know we got this far.
    print("Browser opened and reached Google successfully!")
    
    # STEP 4: Keep the window open for 15 seconds.
    # Without this, the script would finish and close the window instantly.
    # We use this during testing to visually verify the content loaded.
    time.sleep(5) 

except Exception as e:
    # If anything goes wrong above (no internet, Chrome version mismatch, etc.)
    # this block will catch the error and print it so you can troubleshoot.
    print(f"An error occurred: {e}")

finally:
    # STEP 5: THE MOST IMPORTANT STEP.
    # The 'finally' block runs NO MATTER WHAT (even if the code crashed).
    # .quit() shuts down the browser and clears it from your laptop's RAM.
    # This prevents your computer from slowing down or crashing.
    driver.quit()
    print("Browser closed safely and memory cleared.")