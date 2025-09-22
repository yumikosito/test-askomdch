from behave import given, when, then
from playwright.sync_api import expect
from pages.cart_page import CartPage
from features.config import BASE_URL
import re
import random
removed_product = ""

@given('I have items in my shopping cart')
def step_impl(context):
    try:
        context.cart_page = CartPage(context.page)
        context.cart_page.add_random_items()

    except Exception as e:
        print(f"Error adding items to cart: {e}")
        raise

@given('I am on the cart page')
def step_impl(context):
    try:
        context.cart_page = CartPage(context.page)
        context.cart_page.navigate_to_cart(BASE_URL)
    except Exception as e:
        print(f"Error navigating to cart page: {e}")
        raise

@given('I have an item with quantity "{quantity}" in my cart')
def step_impl(context, quantity):
    try:
        context.cart_page = CartPage(context.page)
        context.target_product = context.cart_page.find_item_with_quantity(quantity)
    except Exception as e:
        print(f"Error setting cart item quantity: {e}")
        raise


@when('I add the "{product}" to the cart')
def step_impl(context, product):
    try:
       context.cart_page = CartPage(context.page)
       context.cart_page.add_product_to_cart(product)
    except Exception as e:
        print(f"Error clicking Add to Cart button: {e}")
        raise

@when('I remove an item')
def step_impl(context):
    try:
        first_item = context.page.locator('.cart_item').first
        product_name_element = first_item.locator('.product-name a')
        context.removed_product = product_name_element.text_content().strip()

        remove_button = first_item.locator('.product-remove .remove')
        remove_button.click()

        context.page.wait_for_load_state("networkidle")
        
    except Exception as e:
        print(f"Error removing item: {e}")
        raise

@when('I change the quantity to "{new_quantity}"')
def step_impl(context, new_quantity):
    try:
        product_row = context.page.locator('.cart_item').filter(
            has_text=context.target_product['name']
        )
        
        qty_input = product_row.locator('.quantity input')
        qty_input.clear()
        qty_input.fill(new_quantity)
        context.new_quantity = new_quantity
        
        print(f"Changed quantity of {context.target_product['name']} to {new_quantity}")
        
    except Exception as e:
        print(f"Error changing quantity: {e}")
        raise

@when('I update the cart')
def step_impl(context):
    try:
        context.cart_page = CartPage(context.page)
        context.cart_page.update_cart()
    except Exception as e:
        print(f"Error clicking Update Cart button: {e}")
        raise

@when('I view the cart page')
def step_impl(context):
    try:
        context.cart_page = CartPage(context.page)
        context.cart_page.navigate_to_cart(BASE_URL)
    except Exception as e:
        print(f"Error viewing cart page: {e}")
        raise

@then('the "{product}" should be added to my cart')
def step_impl(context, product):
    try:
        context.cart_page = CartPage(context.page)
        context.cart_page.navigate_to_cart(BASE_URL)
        context.cart_page.verify_product_in_cart(product)

    except Exception as e:
        print(f"Error verifying item added to cart: {e}")
        raise


@then('the item should be removed from the cart')
def step_impl(context):
    try:
        product_in_cart = context.page.locator(f'.product-name a:has-text("{context.removed_product}")')
        expect(product_in_cart).to_have_count(0)
    except Exception as e:
        print(f"Error verifying item removed from cart: {e}")
        raise


@then('the item quantity should be updated to "{expected_quantity}"')
def step_impl(context, expected_quantity):
    try:
        product_row = context.page.locator('.cart_item').filter(
            has_text=context.target_product['name']
        )
        
        qty_input = product_row.locator('.quantity input')
        actual_quantity = qty_input.input_value()
        
        assert actual_quantity == expected_quantity
    except Exception as e:
        print(f"Error verifying quantity: {e}")
        raise

@then('the subtotal should equal the sum of all item prices')
def step_impl(context):
    try:
        cart_items = context.page.locator('.cart_item').all()
        total_calculated = 0.0
    
        
        for item in cart_items:
            name = item.locator('.product-name a').text_content().strip()
            unit_price_text = item.locator('.product-price .amount').text_content().strip()
            quantity = int(item.locator('.quantity input').input_value())
            subtotal_text = item.locator('.product-subtotal .amount').text_content().strip()
            
            unit_price = float(unit_price_text.replace('$', '').replace(',', ''))
            subtotal = float(subtotal_text.replace('$', '').replace(',', ''))
            
            expected_item_subtotal = unit_price * quantity
            
            assert abs(subtotal - expected_item_subtotal) < 0.01, \
                f"Price calculation error for {name}: {quantity} × ${unit_price:.2f} " \
                f"should be ${expected_item_subtotal:.2f}, but got ${subtotal:.2f}"
            
            total_calculated += subtotal
        
        cart_total_element = context.page.locator('.cart-subtotal .amount, .order-total .amount').first
        cart_total_text = cart_total_element.text_content().strip()
        cart_total = float(cart_total_text.replace('$', '').replace(',', ''))
        
        assert total_calculated == cart_total
        
    except Exception as e:
        print(f"Error verifying prices: {e}")
        raise
