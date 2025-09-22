from playwright.sync_api import Page, expect

class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.product_title = page.locator("h1.product_title")
        self.description = page.locator(".woocommerce-product-details__short-description")
        self.main_image = page.locator(".woocommerce-product-gallery__image")
        
        self.reviews_tab = page.get_by_role("tab", name="Reviews")
        self.reviews_section = page.locator("#tab-title-reviews")
        self.no_reviews_text = page.get_by_text("There are no reviews yet")
        self.comment_input = page.locator("#comment")
        self.author_input = page.locator("#author")
        self.email_input = page.locator("#email")
        self.submit_button = page.locator('input[type="submit"]')
        self.comment_container = page.locator(".comment_container")
        self.rating_element = page.locator(".star-rating")
        self.description_element = page.locator(".description")
        
        self.stock_info = page.locator(".stock")
        self.in_stock_label = page.locator(".stock.in-stock")
        self.out_of_stock_label = page.locator(".stock.out-of-stock")
        
        self.size_select = page.locator("select#size")
        self.size_options = page.locator(".size-options")
        self.color_select = page.locator("select#color")


    def navigate_to_product(self, product_name: str):
        product_link = self.page.get_by_role("link", name=product_name, exact=True).first
        product_link.wait_for(state="visible", timeout=10000)
        product_link.click()
        self.page.wait_for_load_state("networkidle")


    def verify_product_title(self, expected_title: str):
        expect(self.product_title).to_have_text(expected_title)
    

    def verify_product_description(self):
        expect(self.description).to_be_visible()
        desc_text = self.description.text_content()
        assert len(desc_text.strip()) > 0

    def verify_product_images(self):
        expect(self.main_image).to_be_visible()

    def go_to_reviews(self):
        if self.reviews_tab.is_visible():
            self.reviews_tab.click()
            self.page.wait_for_load_state("networkidle")

    def verify_reviews_section(self):
        expect(self.reviews_section).to_be_visible()

    def verify_size_dropdown(self):
        expect(self.size_select).to_be_visible()

    def verify_size_options(self):
        expect(self.size_options).to_be_visible()

    def verify_color_selection(self):
        expect(self.color_select).to_be_visible()
        
    def verify_stock_status(self):
        expect(self.stock_info).to_be_visible()
    
    def review(self, rating: int, comment: str, author: str, email: str):
        if rating is not None:
            self.page.locator(f".star-{rating}").click()
        
        self.comment_input.fill(comment)
        self.author_input.fill(author)
        self.email_input.fill(email)
    
