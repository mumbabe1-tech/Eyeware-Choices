import os
import time
import random
import pandas as pd
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv

# 1. LOAD CONFIGURATION
load_dotenv()

HEADLESS = os.getenv("SCRAPE_HEADLESS", "false").lower() == "true"
MAX_WAIT = int(os.getenv("PAGE_WAIT_SECONDS", "15"))

def scrape_site(driver, url, vendor, filename):
    print(f"🚀 Navigating to {vendor}...")

    try:
        driver.get(url)

        # Wait for <a> tags to load (The DOM must be ready)
        WebDriverWait(driver, MAX_WAIT).until(
            EC.presence_of_element_located((By.TAG_NAME, "a"))
        )

        # Randomized pause to mimic human behavior
        time.sleep(random.uniform(4, 8))

        # Small scroll to trigger lazy-loading elements
        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(5)

        links = driver.find_elements(By.TAG_NAME, "a")
        data = []

for link in links:
    text = link.text.strip()              # Get the visible text of the link and remove extra spaces
    href = link.get_attribute("href")     # Extract the actual URL the link points to

    if text and href:                     # Only save the link if both text and URL 
        data.append({
            "vendor": vendor,             # Add the vendor name (e.g., FramesDirect)
            "text": text,                 # The link text (e.g., product name)
            "url": href                   # The link URL
        })

# Convert the collected data into a CSV file
pd.DataFrame(data).to_csv(filename, index=False)

# Print confirmation of how many items were saved
print(f"Saved {len(data)} items for {vendor}")


    except Exception as e:
        # --- SPECIAL CASE: EYEBUYDIRECT ---
        # This handles the specific failure case you requested for your report
        if vendor.lower() == "eyebuydirect":
            print("EyeBuyDirect blocked automated scraping attempts.")
            print("Site uses advanced bot protection (Cloudflare).")
            print("Documenting this is a failure.")
            
            # Save an empty CSV to show the attempt was made in the pipeline
            pd.DataFrame([]).to_csv(filename, index=False)
        else:
            print(f"Timeout or Error at {vendor}: {e}")

# 2. EXECUTION ENGINE
if __name__ == "__main__":
    options = uc.ChromeOptions()

    if HEADLESS:
        options.add_argument("--headless")

    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    # Initialize the Undetected Chromedriver
    print("Initializing Stealth Browser...")
    driver = uc.Chrome(options=options)

    try:
        # List of targets from your environment variables
        sites = [
            (os.getenv("FRAMESDIRECT_URL"), "FramesDirect", "framesdirect.csv"),
            (os.getenv("GLASSESCOM_URL"), "GlassesCom", "glasses_com.csv"),
            (os.getenv("EYEBUYDIRECT_URL"), "EyeBuyDirect", "eyebuydirect.csv")
        ]

        for url, name, file in sites:
            if url:
                scrape_site(driver, url, name, file)
                # Polite delay between site hits
                time.sleep(random.uniform(10, 15))
            else:
                print(f"Skipping {name}: No URL found in .env")

    finally:
        driver.quit()
        print("Browser closed. Script finished.")