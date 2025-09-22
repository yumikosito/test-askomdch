from behave import given, when, then
from playwright.sync_api import expect
from pages.checkout_page import CheckoutPage
from features.config import BASE_URL
import re


@given('I go to the checkout page')
def step_impl(context):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.navigate_to_checkout(BASE_URL)
    except Exception as e:
        print(f"Error navigating to checkout page: {e}")
        raise

@when('I enter an invalid zip code "{zip_code}"')
def step_impl(context, zip_code):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.enter_zip_code(zip_code)

    except Exception as e:
        print(f"Error entering zip code: {e}")
        raise

@when('I enter "{code}" in the coupon field')
def step_impl(context, code):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.apply_coupon(code)
    except Exception as e:
        print(f"Error applying coupon: {e}")
        raise

@when('I select "{method}" as payment method')
def step_impl(context, method):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.select_payment_method(method)
    except Exception as e:
        print(f"Error selecting payment method: {e}")
        raise


@when('I select "{option}"')
def step_impl(context, option):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.initial_shipping = context.checkout_page.select_shipping_option(option)

    except Exception as e:
        print(f"Error selecting shipping option: {e}")
        raise


@then('the payment method should be accepted')
def step_impl(context):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.verify_payment_accepted()

    except Exception as e:
        print(f"Error verifying payment acceptance: {e}")
        raise

@then('I should proceed to order review')
def step_impl(context):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.verify_order_review()

    except Exception as e:
        print(f"Error verifying order review: {e}")
        raise

@then('the shipping cost should be updated in the order summary')
def step_impl(context):
    try:
        if hasattr(context, 'initial_shipping'):
            current_shipping = context.page.locator(".shipping .amount").text_content()
            assert current_shipping != context.initial_shipping
    except Exception as e:
        print(f"Error verifying shipping cost update: {e}")
        raise


@then('I should see an error coupon message')
def step_impl(context):
    try:
        context.checkout_page = CheckoutPage(context.page)
        context.checkout_page.verify_coupon_error()
  
    except Exception as e:
        print(f"Error: {e}")
        raise
