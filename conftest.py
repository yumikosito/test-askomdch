import pytest
from playwright.sync_api import Page
import random
import string

class UserData:
    def __init__(self):
        self.username = ""
        self.email = ""
        self.password = ""

class ProductData:
    def __init__(self):
        self.category = "women"
        self.product = "Jeans"

@pytest.fixture(scope="class")
def shared_user_data():
    return UserData()

@pytest.fixture(scope="class")
def shared_product_data():
    return ProductData()

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context"""
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
    }

@pytest.fixture
def test_user():
    """Generate unique test user data"""
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return {
        "username": f"testuser_{random_suffix}",
        "email": f"testuser_{random_suffix}@test.com",
        "password": "TestPassword123!"
    }