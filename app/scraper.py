import time
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def fetch_article(keyword):
    try:
        # Configure Chrome in headless mode
        chrome_options = Options()
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.binary_location = "/usr/bin/chromium"

        # Use Selenium 4 Service API
        service = Service("/usr/bin/chromedriver")
        driver = webdriver.Chrome(service=service, options=chrome_options)

        # Go to Wired search page
        driver.get("https://www.wired.com/search/")
        time.sleep(2)

        # Enter keyword in search box
        try:
            search_box = driver.find_element(By.ID, "search-text-field-q")
            search_box.send_keys(keyword)
            search_box.send_keys(Keys.RETURN)
            time.sleep(3)
        except Exception as e:
            return None, f"Search box error: {str(e)}"

        # Get first result link
        try:
            first_result = driver.find_element(By.CSS_SELECTOR, "li.archive-item-component a")
            article_url = first_result.get_attribute("href")
        except Exception as e:
            return None, f"No results found: {str(e)}"

        # Fetch article content
        response = requests.get(article_url)
        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = [p.get_text() for p in soup.find_all("p")]

        if not paragraphs:
            return article_url, "No content found."

        text = " ".join(paragraphs)
        summary = " ".join(text.split(".")[:3]) + "."

        return article_url, summary

    except Exception as e:
        return None, f"Scraper error: {str(e)}"

    finally:
        try:
            driver.quit()
        except:
            pass
