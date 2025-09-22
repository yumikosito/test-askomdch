from behave import given, when, then
from playwright.sync_api import expect
from pages.profile_page import ProfilePage


@given('I am on the Account details page')
def step_impl(context):
    try:
        details_link = context.page.get_by_role("link", name="Account details", exact=True)
        details_link.wait_for(state="visible", timeout=10000)
        details_link.click()
        context.page.wait_for_load_state("networkidle")

        form = context.page.locator(".woocommerce-EditAccountForm")
        expect(form).to_be_visible()
    except Exception as e:
        print(f"Error navigating to account details: {e}")
        raise

@given('I updated the First and Last name for the first time')
def step_impl(context):
    first_name_value = context.page.locator("#account_first_name").input_value()
    if not first_name_value: 
        context.page.locator("#account_first_name").fill("FirstName")
    
    last_name_value = context.page.locator("#account_last_name").input_value()
    if not last_name_value: 
        context.page.locator("#account_last_name").fill("LastName")
    
    if not first_name_value or not last_name_value:
        context.page.get_by_role("button", name="Save changes").click()

@when('I update "{input}" to "{change}"')
def step_impl(context, input, change):
    try:
        field_map = {
            "First name": "account_first_name",
            "Last name": "account_last_name",
            "Display name": "account_display_name",
            "Email address": "account_email"
        }
        
        field_id = field_map[input]
        context.page.locator(f"#{field_id}").fill(change)
        

        context.page.get_by_role("button", name="Save changes").click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error updating {input}: {e}")
        raise

@then('I should see a success message "{message}"')
def step_impl(context, message):
    try:
        success_message = context.page.locator(".woocommerce-message")
        expect(success_message).to_contain_text(message)
    except Exception as e:
        print(f"Error verifying success message: {e}")
        raise

@then('my profile should display the updated information with the "{input}" "{change}"')
def step_impl(context, input, change):
    try:
        field_map = {
            "First name": "account_first_name",
            "Last name": "account_last_name",
            "Display name": "account_display_name",
            "Email address": "account_email"
        }
        
        field_id = field_map[input]
        expect(context.page.locator(f"#{field_id}")).to_have_value(change)
        
    except Exception as e:
        print(f"Error verificating change {input}: {e}")
        raise

@given('I am on the Addresses page')
def step_impl(context):
    try:
        addresses_link = context.page.get_by_role("link", name="Addresses", exact=True)
        addresses_link.wait_for(state="visible", timeout=10000)
        addresses_link.click()
        context.page.wait_for_load_state("networkidle")
        
        expect(context.page.locator(".woocommerce-MyAccount-content")).to_contain_text("The following addresses will be used on the checkout page by default.")
    except Exception as e:
        print(f"Error navigating to addresses: {e}")
        raise

@when('I Add/Edit a "{type_address}" address')
def step_impl(context, type_address):
    try:
        link = context.page.locator(f'a[href*="edit-address/{type_address.lower()}"]')
        link.wait_for(state="visible")
        link.click()

        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error clicking Add {type_address} address: {e}")
        raise

@when('I enter valid "{type_address}" address details')
def step_impl(context,type_address):
    try:
        context.profile_page = ProfilePage(context.page)
        address_type = type_address.lower()

        context.page.locator(f"#{address_type}_first_name").fill("Test")
        context.page.locator(f"#{address_type}_last_name").fill("User")
        context.page.locator(f"#{address_type}_company").fill("Test Company")
        context.page.locator(f"#{address_type}_country").select_option("Switzerland")
        context.page.locator(f"#{address_type}_address_1").fill("123 Test St")
        context.page.locator(f"#{address_type}_city").fill("Test City")
        context.page.locator(f"#{address_type}_postcode").fill("5000")
        context.page.locator(f"#{address_type}_phone").fill("1234567890")
        context.page.locator(f"#{address_type}_email").fill("test@example.com")

        if(context.page.locator(f"#{address_type}_state").is_visible()):
            context.profile_page.fill_billing_state("Aargau", address_type)
        
        # context.page.get_by_role("button", name="Save address").click()
        context.page.wait_for_load_state("networkidle")
    except Exception as e:
        print(f"Error entering address details: {e}")
        raise

@then('the new address should be added to my "{type_address}" address')
def step_impl(context, type_address):
    try:
        context.page.get_by_role("button", name="Save address").click()
        if type_address.lower() == "billing":
            address_section = context.page.locator(".u-column1.woocommerce-Address")
        elif type_address.lower() == "shipping":
            address_section = context.page.locator(".u-column2.woocommerce-Address")
        else:
            raise ValueError(f"Unknown address type_address: {type_address}")
        
        address_section.wait_for(state="visible", timeout=5000)
        
        expect(address_section).to_contain_text("Test User")
        expect(address_section).to_contain_text("123 Test St")
    except Exception as e:
        print(f"Error verifying new {type_address} address: {e}")
        raise

@given('I have a saved "{type_address}" address')
def step_impl(context, type_address):
    try:
        if type_address.lower() == "billing":
            address_section = context.page.locator(".u-column1.woocommerce-Address")
        elif type_address.lower() == "shipping":
            address_section = context.page.locator(".u-column2.woocommerce-Address")
        else:
            raise ValueError(f"Unknown address type_address: {type_address}")
        expect(address_section).to_be_visible()
    except Exception as e:
        print(f"Error verifying existing {type_address} address: {e}")
        raise


@when('I delete the "{type_address}" address')
def step_impl(context, type_address):
    try:
        if type_address.lower() == "billing":
            address_section = context.page.locator(".u-column1.woocommerce-Address")
        elif type_address.lower() == "shipping":
            address_section = context.page.locator(".u-column2.woocommerce-Address")
        else:
            raise ValueError(f"Unknown address type_address: {type_address}")

        delete_button = address_section.locator("a:has-text('Delete'), button:has-text('Delete')")
        delete_button.click()
        
    except Exception as e:
        print(f"Error verifying Delete button absence: {e}")
        raise

@then('the "{type_address}" address should be removed from my address book')
def step_impl(context,type_address):
    try:
        if type_address.lower() == "billing":
            address_section = context.page.locator(".u-column1.woocommerce-Address")
        elif type_address.lower() == "shipping":
            address_section = context.page.locator(".u-column2.woocommerce-Address")
        else:
            raise ValueError(f"Unknown address type: {type_address}")
        
        add_link = address_section.locator("a:has-text('Add')")
        expect(add_link).to_be_visible()
        
        expect(address_section).not_to_contain_text("Test User")
        expect(address_section).not_to_contain_text("123 Test St")

    except Exception as e:
        print(f"Error in delete address verification: {e}")
        raise

@given('I am on the payment methods page')
def step_impl(context):
    try:
        payment_link = context.page.get_by_role("link", name="Payment Methods", exact=True)
        payment_link.wait_for(state="visible", timeout=10000)
        payment_link.click()
        context.page.wait_for_load_state("networkidle")

        pattern = r".*/payment-methods/?$"
        expect(context.page).to_have_url(pattern)
    except Exception as e:
        print(f"Error verifying payment methods page: {e}")
        raise

@when('I Add a Payment Method')
def step_impl(context):
    try:
        add_payment_button = context.page.get_by_role("link", name="Add Payment Method")
        add_payment_button.wait_for(state="visible", timeout=10000)
        add_payment_button.click()
        context.page.wait_for_load_state("networkidle")

        pattern = r".*/add-payment/?$"
        expect(context.page).to_have_url(pattern)
    except Exception as e:
        print(f"Error verifying Add Payment Method absence: {e}")
        raise

@when('I save a valid card')
def step_impl(context):
    try:
        context.page.locator("#card_number").fill("4111111111111111")
        context.page.locator("#card_name").fill("Test User")
        context.page.locator("#card_expiry").fill("12/26")
        context.page.locator("#card_cvc").select_option("188")

        context.page.get_by_role("button", name="Save card").click()
        
    except Exception as e:
        print(f"Error in card details verification: {e}")
        raise


@then('I should see the last 4 digits of the card in my saved methods')
def step_impl(context):
    try:
        expect(context.page.locator("#card-information")).to_have_text(re.compile(r"\*{4}\d{4}"))
    except Exception as e:
        print(f"Error in saved card verification: {e}")
        raise

@given('I am on the email preferences page')
def step_impl(context):
    try:
        payment_link = context.page.get_by_role("link", name="Email Preferences", exact=True)
        payment_link.wait_for(state="visible", timeout=10000)
        payment_link.click()
        context.page.wait_for_load_state("networkidle")
        
        pattern = r".*/email-preferences/?$"
        expect(context.page).to_have_url(pattern)
    except Exception as e:
        print(f"Error verifying email preferences page: {e}")
        raise

@when('I change my email preferences')
def step_impl(context):
    try:
        checkbox_email = context.page.locator("#promotional_emails")
        if checkbox_email.is_checked():
            checkbox_email.click()

        assert not checkbox_email.is_checked(), "Email checkbox should be unchecked"

        checkbox_order = context.page.locator("#order_updates")
        if checkbox_order.unchecked():
            checkbox_order.click()
            
        assert checkbox_order.is_checked(), "Checkbox should be unchecked"
    except Exception as e:
        print(f"Error verifying promotional emails checkbox absence: {e}")
        raise