from selenium import webdriver
from selenium.webdriver.common.by import By

# Start Chrome using ChromeDriver
driver = webdriver.Chrome()

# Open NASA website
driver.get("https://www.nasa.gov")

# Find elements with the class name "headline"
headlines = driver.find_elements(By.CLASS_NAME, "headline")

# Print the text of each headline
for headline in headlines:
    print(headline.text.strip())

# Close the browser
driver.quit()
