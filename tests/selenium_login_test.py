import os
import time
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


DEMO_URL = "https://the-internet.herokuapp.com/login"
VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"


def create_driver() -> webdriver.Chrome:

	options = Options()
	options.add_argument("--headless=new")
	options.add_argument("--window-size=1366,768")
	driver = webdriver.Chrome(options=options)
	return driver


def save_screenshot(driver: webdriver.Chrome, name: str) -> None:

	out_dir = Path("outputs") / "screenshots"
	out_dir.mkdir(parents=True, exist_ok=True)
	path = out_dir / f"{name}.png"
	driver.save_screenshot(str(path))


@pytest.fixture
def driver():

	d = create_driver()
	yield d
	d.quit()


def perform_login(driver: webdriver.Chrome, username: str, password: str) -> None:

	driver.get(DEMO_URL)
	user_el = driver.find_element(By.ID, "username")
	pass_el = driver.find_element(By.ID, "password")
	btn_el = driver.find_element(By.CSS_SELECTOR, "button.radius")
	user_el.clear(); user_el.send_keys(username)
	pass_el.clear(); pass_el.send_keys(password)
	btn_el.click()


def test_login_valid_credentials(driver: webdriver.Chrome):

	perform_login(driver, VALID_USERNAME, VALID_PASSWORD)
	time.sleep(0.4)
	save_screenshot(driver, "valid_login")
	message = driver.find_element(By.ID, "flash").text.lower()
	assert "you logged into a secure area" in message


@pytest.mark.parametrize(
	"username,password",
	[
		("wrong", VALID_PASSWORD),
		(VALID_USERNAME, "wrong"),
		("", ""),
	],
)
def test_login_invalid_credentials(driver: webdriver.Chrome, username: str, password: str):

	perform_login(driver, username, password)
	time.sleep(0.4)
	save_screenshot(driver, f"invalid_login_{username or 'empty'}_{password or 'empty'}")
	message = driver.find_element(By.ID, "flash").text.lower()
	assert "your username is invalid" in message or "your password is invalid" in message


