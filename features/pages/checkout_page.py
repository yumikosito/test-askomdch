from playwright.sync_api import Page, expect
import re

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_title = page.locator("h1.has-text-align-center")
        self.postcode_field = page.locator("#billing_postcode")
        self.coupon_link = page.get_by_role("link", name="Click here to enter your code")
        self.coupon_field = page.locator("#coupon_code")
        self.apply_coupon_button = page.get_by_role("button", name="Apply coupon")
        self.place_order_button = page.get_by_role("button", name="Place order")
        self.error_message = page.locator(".woocommerce-error")
        self.order_details = page.locator(".woocommerce-order-details")
        self.shipping_cost = page.locator(".shipping .amount")
        
        self.payment_methods = {
            "Direct bank transfer": page.locator("#payment_method_bacs"),
            "Cash on delivery": page.locator("#payment_method_cod")
        }
    
    def navigate_to_checkout(self, base_url: str):
        self.page.get_by_role("link", name="Proceed to checkout").click()
        self.page.wait_for_load_state("networkidle")
        expect(self.page).to_have_url(base_url + "checkout/")
        expect(self.checkout_title).to_have_text("Checkout")

    def enter_zip_code(self, zip_code: str):
        self.postcode_field.fill(zip_code)
        self.place_order_button.click()
        self.page.wait_for_load_state("networkidle")

        expect(self.postcode_field).to_have_value(zip_code)
    
    def apply_coupon(self, code: str):
        self.coupon_link.click()
        self.coupon_field.fill(code)
        self.apply_coupon_button.click()
        self.page.wait_for_load_state("networkidle")

        expect(self.coupon_field_field).to_have_value(code)
    
    def select_payment_method(self, method: str):
        if method not in self.payment_methods:
            raise ValueError(f"Unknown payment method: {method}")
        self.payment_methods[method].check()
        self.page.wait_for_load_state("networkidle")
    
    def select_shipping_option(self, option: str):
        initial_cost = None
        if self.shipping_cost.is_visible():
            initial_cost = self.shipping_cost.text_content()
        
        shipping_option = self.page.get_by_text(option, exact=True)
        if shipping_option.count() == 0:
            available_options = self.page.locator('[name="shipping_method[0]"]').all()
            if len(available_options) > 0:
                available_options[0].click()
                self.page.wait_for_load_state("networkidle")
                return initial_cost
            else:
                raise ValueError(f"No shipping options available. Requested option '{option}' not found.")
        
        shipping_option.click()
        self.page.wait_for_load_state("networkidle")
        return initial_cost

    def verify_payment_accepted(self):
        expect(self.error_message).not_to_be_visible()
        self.place_order_button.click()
    
    def verify_order_review(self):
        expect(self.page).to_have_url(re.compile(".*checkout/order-received/.*"))
        expect(self.order_details).to_be_visible()
    
    def verify_coupon_error(self):
        expect(self.error_message).to_be_visible(timeout=5000)
        pattern = re.compile(r'Coupon.*does not exist', re.IGNORECASE)        
        expect(self.error_message).to_have_text(pattern)