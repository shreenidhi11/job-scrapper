from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup

options = Options()
# options.add_argument("--headless")  # run in background
driver = webdriver.Chrome(options=options)

driver.get("https://careers.sig.com/search-results?keywords=Software")  # <-- replace with actual URL
try:
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "ul.au-target[role='list']"))
    )
except:
    print("Job listings did not load in time.")
    driver.quit()
    exit()

html = driver.page_source

soup = BeautifulSoup(html, "html.parser")
job_listing_container = soup.select_one('ul.au-target[role="list"]')

job_items = soup.select('li.jobs-list-item')
for job in job_items:

    job_title = job.find('a').get('aria-label')

    job_link = job.find('a').get('href')

    location_tag = job.find("span", class_="job-location")
    if location_tag:
        # Remove sr-only span
        sr_only = location_tag.find("span", class_="sr-only")
        if sr_only:
            sr_only.extract()

        # Get only the visible text
        location = location_tag.get_text(strip=True)
    else:
        location = None

    if "United States" not in location:
        continue

    print({
        "title": job_title,
        "location": location,
        "link": job_link
    })

# add the listings in a text file.

driver.quit()