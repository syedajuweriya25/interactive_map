from selenium import webdriver # type: ignore
from selenium.webdriver.common.by import By # type: ignore
from selenium.webdriver.common.keys import Keys # type: ignore
from selenium.webdriver.support.ui import WebDriverWait # type: ignore
from selenium.webdriver.support import expected_conditions as EC # type: ignore
import time

#from_location = input('From location: ')
#destination = input('Destination: ')

website = 'https://www.openstreetmap.org/#map=4/21.86/82.71'
path = 'C:\Scrapping_j\chromedriver.exe'

driver = webdriver.Chrome(path)
driver.get(website)
time.sleep(3)  # Wait for page to load

# Wait up to 10 seconds for the search bar element to be present
wait = WebDriverWait(driver, 10)
search_bar = wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[3]/div[1]/div[1]/form[1]/div')))
time.sleep(3)
destination_bar = search_bar.find_element(By.TAG_NAME, 'input')
destination_bar.send_keys('bangalore, india')
destination_bar.submit()

direction_bar = search_bar.find_element(By.TAG_NAME, 'a')
direction_bar.click()

time.sleep(4)
search_bar2 = driver.find_element(By.XPATH, '/html/body/div[3]/div[1]/div[1]/form[2]/div/div[2]/div/div[1]')
from_bar = search_bar2.find_element(By.NAME, 'route_from')
from_bar.send_keys('mysore, india')
print("Form submitted, waiting for results...")
from_bar.send_keys(Keys.RETURN)

# Wait for the results to load instead of fixed sleep time
try:
    wait = WebDriverWait(driver, 30)
    information_bar = wait.until(EC.presence_of_element_located((By.ID, 'directions_route')))
    print("Results loaded!")
except Exception as e:
    print(f"Error waiting for results: {e}")
    driver.quit()
    exit()

information = information_bar.find_elements(By.TAG_NAME, 'output')
# distance = information[0].get_attribute('innerHTML')
time = information[1].get_attribute('outerHTML')
distance = driver.find_element(By.XPATH, '/html/body/div[3]/div[1]/div[8]/div[3]/div[2]/table/thead/tr/td[1]/span[1]/output[1]').text

driver.quit()

print(f'\nDistance: {distance}')
print(f'Time: {time}\n')