from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from time import sleep

browser = webdriver.Chrome()
browser.maximize_window
sleep(2)
browser.get("https://youtube.com")
sleep(2)
element = browser.find_element("name","search_query")
search = "asus tuf gaming a15 graphite black"
for char in search:
    element.send_keys(char)
    sleep(0.2)
element.send_keys(Keys.ENTER)
sleep(2)
firstshort = browser.find_element("xpath",'//*[@id="contents"]/grid-shelf-view-model[1]/div[1]/div/div[1]/ytm-shorts-lockup-view-model-v2/ytm-shorts-lockup-view-model')
firstshort.click()
sleep(30)
while True:
    next_btn = browser.find_element("xpath",'//*[@id="navigation-button-down"]/ytd-button-renderer/yt-button-shape/button/yt-touch-feedback-shape')
    next_btn.click()
    sleep(10)