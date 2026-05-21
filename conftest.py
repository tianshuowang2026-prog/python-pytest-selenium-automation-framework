import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

ROOT = Path(__file__).parent

@pytest.fixture(scope="session")
def base_url():
    return (ROOT / "demo_app" / "index.html").resolve().as_uri()

@pytest.fixture(scope="session")
def users():
    with open(ROOT / "test_data" / "users.json", encoding="utf-8") as f:
        return json.load(f)

@pytest.fixture
def driver():
    browser = os.getenv("BROWSER", "chrome").lower()
    headless = os.getenv("HEADLESS", "true").lower() == "true"

    if browser == "edge":
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1366,768")
        driver = webdriver.Edge(options=options)
    else:
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1366,768")
        driver = webdriver.Chrome(options=options)

    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def api_base_url():
    return "http://127.0.0.1:8000"

@pytest.fixture(scope="session", autouse=True)
def api_server():
    process = subprocess.Popen(
        [sys.executable, str(ROOT / "demo_app" / "api_server.py")],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    time.sleep(1)
    yield
    process.terminate()
    process.wait(timeout=5)
