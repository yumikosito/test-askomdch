from playwright.sync_api import Page, expect
import re
import random

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_form = page.locator(".woocommerce-cart-form")
        self.cart_items = page.locator('.cart_item')
        self.update_cart_button = page.get_by_role("button", name="Update cart")
        self.cart_subtotal = page.locator('.cart-subtotal .amount, .order-total .amount').first

    def navigate_to_cart(self, base_url: str):
        cart_link = self.page.get_by_role("link", name="Cart", exact=True)
        if cart_link.is_visible():
            cart_link.click()
        else:
            self.page.goto(base_url + "cart")
        
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(1000)
        
        expect(self.page).to_have_url(re.compile(r".*/cart/?$"))
        expect(self.cart_form).to_be_visible()

    def add_random_items(self, max_items: int = 3):
        add_buttons = self.page.locator('.add_to_cart_button').all()
        num_products = random.randint(1, min(max_items, len(add_buttons)))
        selected_buttons = random.sample(add_buttons, num_products)

        for button in selected_buttons:
            button.click()
            self.page.wait_for_timeout(1000)
    
    def add_product_to_cart(self, product_name: str):
        product_container = self.page.locator('.astra-shop-summary-wrap').filter(
            has_text=re.compile(product_name, re.IGNORECASE)
        )
        add_button = product_container.locator('.add_to_cart_button')
        add_button.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(1000)

    def find_item_with_quantity(self, quantity: str) -> dict:
        cart_items = self.cart_items.all()
        
        for item in cart_items:
            qty_input = item.locator('.quantity input')
            current_qty = qty_input.input_value()
            
            if current_qty == quantity:
                return {
                    'name': item.locator('.product-name a').text_content().strip(),
                    'unit_price': item.locator('.product-price .amount').text_content().strip(),
                    'initial_quantity': current_qty,
                    'initial_subtotal': item.locator('.product-subtotal .amount').text_content().strip()
                }
                
        
        first_item = cart_items[0]
        qty_input = first_item.locator('.quantity input')
        qty_input.clear()
        qty_input.fill(quantity)
        
        self.update_cart_button.click()
        self.page.wait_for_load_state("networkidle")
        
        return {
            'name': first_item.locator('.product-name a').text_content().strip(),
            'unit_price': first_item.locator('.product-price .amount').text_content().strip(),
            'initial_quantity': quantity,
            'initial_subtotal': first_item.locator('.product-subtotal .amount').text_content().strip()
        }

    def update_cart(self):
        self.update_cart_button.wait_for(state="visible", timeout=5000)
        self.update_cart_button.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(2000)

    def verify_product_in_cart(self, product_name: str):
        self.cart_form.wait_for(state="visible", timeout=5000)
        product_link = self.page.locator('.product-name').filter(
            has_text=re.compile(product_name, re.IGNORECASE)
        )
        
        expect(product_link).to_be_visible(timeout=5000)
        expect(product_link).to_contain_text(re.compile(product_name, re.IGNORECASE))

    def verify_subtotals(self):
        """Verify all item subtotals and cart total are correct"""
        cart_items = self.cart_items.all()
        total_calculated = 0.0
        
        for item in cart_items:
            name = item.locator('.product-name a').text_content().strip()
            unit_price_text = item.locator('.product-price .amount').text_content().strip()
            quantity = int(item.locator('.quantity input').input_value())
            subtotal_text = item.locator('.product-subtotal .amount').text_content().strip()
            
            unit_price = float(unit_price_text.replace('$', '').replace(',', ''))
            subtotal = float(subtotal_text.replace('$', '').replace(',', ''))
            
            expected_item_subtotal = unit_price * quantity
            
            assert abs(subtotal - expected_item_subtotal) < 0.01
            
            total_calculated += subtotal
        
        cart_total_text = self.cart_subtotal.text_content().strip()
        cart_total = float(cart_total_text.replace('$', '').replace(',', ''))
        
        assert total_calculated == cart_total