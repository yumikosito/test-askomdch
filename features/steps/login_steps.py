from behave import given, when, then
from playwright.sync_api import expect
from pages.login_page import LoginPage
from features.config import BASE_URL

@given('I am on the Account page')
def step_impl(context):
    try:
        context.page.goto(BASE_URL)
        context.page.wait_for_load_state("networkidle")
        account_link = context.page.get_by_role("link", name="Account", exact=True)
        account_link.wait_for(state="visible", timeout=5000)
        account_link.click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error navigating to Account page: {e}")
        raise

@given('I am logged in')
def step_impl(context):
    try:
        context.username = "testuser501"
        context.password = "ValidPass123!"
        context.login_page = LoginPage(context.page)
        context.login_page.login(
            username=context.username,
            password=context.password,
        )

        expect(context.page.get_by_role("link", name="Log out")).to_be_visible()
        expect(context.page.locator(".woocommerce-MyAccount-content")).to_contain_text("Hello")
    except Exception as e:
        print(f"Error during login: {e}")
        raise

@when('I enter valid registration details')
def step_impl(context):
    try:
        context.login_page = LoginPage(context.page)
        context.username = "testuser_507"
        context.email = "usertest_507@example.com"
        context.password = "ValidPass123!"
        context.login_page.register(
            username=context.username,
            email=context.email,
            password=context.password
        )
    except Exception as e:
        print(f"Error entering registration details: {e}")
        raise

@when('I register with "{username}" as username')
def step_impl(context, username):
    try:
        username_field = context.page.locator("#reg_username")
        username_field.wait_for(state="visible", timeout=5000)
        username_field.fill(username)
    except Exception as e:
        print(f"Error entering username: {e}")
        raise

@when('I register with "{email}" as email')
def step_impl(context, email):
    try:
        email_field = context.page.locator("#reg_email")
        email_field.wait_for(state="visible", timeout=5000)
        email_field.fill(email)
    except Exception as e:
        print(f"Error entering email: {e}")
        raise

@when('I register with "Pass123" as password')
def step_impl(context):
    try:
        password_field = context.page.locator("#reg_password")
        password_field.wait_for(state="visible", timeout=5000)
        password_field.fill("Pass123")
        context.page.get_by_role("button", name="Register").click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error entering password and registering: {e}")
        raise

@when('I enter "{username}" as username or email')
def step_impl(context, username):
    try:
        username_field = context.page.locator("#username")
        username_field.wait_for(state="visible", timeout=5000)
        username_field.fill(username)
    except Exception as e:
        print(f"Error entering username/email: {e}")
        raise

@when('I enter "{password}" as password')
def step_impl(context, password):
    try:
        password_field = context.page.locator("#password")
        password_field.wait_for(state="visible", timeout=5000)
        password_field.fill(password)
        context.page.get_by_role("button", name="Log in").click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error entering password and logging in: {e}")
        raise

@when('I click on "Forgot Password" link')
def step_impl(context):
    try:
        forgot_link = context.page.get_by_role("link", name="Lost your password?")
        forgot_link.wait_for(state="visible", timeout=5000)
        forgot_link.click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error clicking forgot password link: {e}")
        raise

@when('I submit the password reset form')
def step_impl(context):
    try:
        reset_button = context.page.get_by_role("button", name="Reset password")
        reset_button.wait_for(state="visible", timeout=5000)
        reset_button.click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error submitting password reset form: {e}")
        raise

@when('I leave empty the "{type}" input "{credential}"')
def step_impl(context, type, credential):
    try:
        context.login_page = LoginPage(context.page)
        username = "test1234"
        email = "hi@test.com"
        password = "Test1234"

        if (type=="register"):
            if credential == "username":
                context.login_page.register("", email, password)
            elif credential == "email":
                context.login_page.register(username, "", password) 
            elif credential == "password":
                context.login_page.register(username, email, "") 
            elif credential == "all":
                context.login_page.register("", "", "")

        elif (type=="login"):
            if credential == "username":
                context.login_page.login("", password)  
            elif credential == "password":
                context.login_page.login(username, "")
            elif credential == "all":
                context.login_page.login("", "") 
    except Exception as e:
        print(f"Error handling empty {credential} in {type}: {e}")
        raise

@when('I try to recover password with "{recover}" as username or email')
def step_impl(context, recover):
    try:
        if recover != "<empty>":
            user_field = context.page.locator("#user_login")
            user_field.wait_for(state="visible", timeout=5000)
            user_field.fill(recover)

        reset_button = context.page.get_by_role("button", name="Reset password")
        reset_button.wait_for(state="visible", timeout=5000)
        reset_button.click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error attempting password recovery: {e}")
        raise

@when('I click on "Log out"')
def step_impl(context):
    try:
        logout_link = context.page.get_by_role("link", name="Log out")
        logout_link.wait_for(state="visible", timeout=5000)
        logout_link.click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error clicking logout: {e}")
        raise

@then('I should see a successful registration message')
def step_impl(context):
    try:
        success_message = context.page.locator(".woocommerce-MyAccount-content")
        expect(success_message).to_contain_text("Register successful")
    except Exception as e:
        print(f"Error verifying registration success: {e}")
        raise

@then('I should see an error message "{message}"')
def step_impl(context, message):
    try:
        error_element = context.page.locator(".woocommerce-error")
        expect(error_element).to_be_visible(timeout=5000)
        actual_text = error_element.text_content()
        actual_text = " ".join(actual_text.split())
        assert message in actual_text, f"Expected '{message}' to be in '{actual_text}'"
    except Exception as e:
        print(f"Error verifying error message: {e}")
        raise

@then('I should remain on the login/register page')
def step_impl(context):
    try:
        login_button = context.page.get_by_role("button", name="Log in")
        expect(login_button).to_be_visible()
    except Exception as e:
        print(f"Error verifying login page: {e}")
        raise

@then('I should be redirected to the profile page')
def step_impl(context):
    try:
        logout_link = context.page.get_by_role("link", name="Log out")
        expect(logout_link).to_be_visible()
        expect(context.page.locator(".woocommerce-MyAccount-content")).to_contain_text("Hello")
    except Exception as e:
        print(f"Error verifying profile page redirect: {e}")
        raise

@then('I should see a message "{message}"')
def step_impl(context, message):
    try:
        success_message = context.page.locator("div.woocommerce-message")
        expect(success_message).to_contain_text(message)
    except Exception as e:
        print(f"Error verifying success message: {e}")
        raise

@then('I should be redirected to the Account page')
def step_impl(context):
    try:
        login_button = context.page.get_by_role("button", name="Log in")
        register_button = context.page.get_by_role("button", name="Register")
        expect(login_button).to_be_visible()
        expect(register_button).to_be_visible()
    except Exception as e:
        print(f"Error verifying Account page redirect: {e}")
        raise
