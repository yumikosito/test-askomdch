from playwright.sync_api import Page, expect
import re

class FiltersPage:
    def __init__(self, page: Page):
        self.page = page
        self.store_link = page.get_by_role("link", name="Store", exact=True)
        
        self.search_field = page.locator("#woocommerce-product-search-field-0")
        self.search_button = page.get_by_role("button", name="Search")
        
        self.category_select = page.locator("select#product_cat")
        self.sort_dropdown = page.locator("select.orderby")
        self.products_container = page.locator(".products")
        self.product_titles = page.locator("h2.woocommerce-loop-product__title")
        self.no_products_message = page.locator(".woocommerce-no-products-found")
        self.category_header = page.locator("h1.woocommerce-products-header__title")
        
        self.sort_values = {
            "price low to high": "price",
            "price high to low": "price-desc",
            "popularity": "popularity"
        }

    def navigate_to_store(self, base_url: str):
        self.page.goto(base_url)
        self.page.wait_for_load_state("networkidle")
        self.store_link.wait_for(state="visible", timeout=10000)
        self.store_link.click()
        self.page.wait_for_load_state("networkidle")
        expect(self.page).to_have_url(base_url + "store/")

    def search_product(self, product: str):
        self.search_field.wait_for(state="visible", timeout=5000)
        self.search_field.fill(product)
        self.search_button.wait_for(state="visible", timeout=5000)
        self.search_button.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(1000)

        expect(self.search_field).to_have_value(product)

    def verify_search_results(self, product: str):
        self.page.wait_for_load_state("networkidle")
        product_titles = self.product_titles.all()
        found = False
        for title in product_titles:
            if product.lower() in title.text_content().lower():
                found = True
                break
        assert found

    def verify_no_products_message(self):
        expect(self.no_products_message).to_have_text("No products were found matching your selection.")

    def select_category(self, category: str):
        self.category_select.wait_for(state="attached")
        self.category_select.click()
        self.page.locator("#product_cat").select_option(category.lower())

    def verify_category_products(self, category: str):
        category_elements = self.page.locator(".ast-woo-product-category").filter(has_text=category)
        category_capitalized = category.capitalize()
        expect(self.category_header).to_have_text(category_capitalized)
        assert category_elements.count() > 0

    def get_product_prices(self) -> list[float]:
        """Get list of product prices"""
        self.page.wait_for_load_state("networkidle")
        self.products_container.wait_for(state="visible", timeout=5000)
        
        prices = []
        products = self.page.locator(".products .product").all()
        
        for product in products:
            has_sale = product.locator(".price del").count() > 0
            
            if has_sale:
                price_element = product.locator(".price ins .woocommerce-Price-amount, .price ins .amount").first
            else:
                price_element = product.locator(".price > .woocommerce-Price-amount, .price > .amount").first
            
            if price_element.is_visible():
                price_text = price_element.text_content().strip()
                price_value = re.sub(r'[^\d.]', '', price_text)
                if price_value:
                    prices.append(float(price_value))
        
        return prices

    def select_sort_option(self, sort: str):
        self.sort_dropdown.wait_for(state="visible", timeout=5000)
        sort_value = self.sort_values.get(sort.lower())
        
        if not sort_value:
            raise ValueError(f"Unknown sort option: {sort}")
        
        self.sort_dropdown.select_option(sort_value)
        self.page.wait_for_load_state("networkidle")

    def verify_sort_order(self, sort: str):
        prices = self.get_product_prices()
        assert len(prices) > 0, "No prices found"

        if sort.lower() == "price low to high":
            expect(self.page).to_have_url(re.compile("orderby=price"))
            for i in range(1, len(prices)):
                assert prices[i] >= prices[i-1], f"Prices not in ascending order: {prices[i-1]} > {prices[i]} at position {i}"
            expect(self.sort_dropdown).to_have_value("price")
        
        elif sort.lower() == "price high to low":
            expect(self.page).to_have_url(re.compile("orderby=price-desc"))
            for i in range(1, len(prices)):
                assert prices[i] <= prices[i-1], f"Prices not in descending order: {prices[i-1]} < {prices[i]} at position {i}"
            expect(self.sort_dropdown).to_have_value("price-desc")
        
        elif sort.lower() == "popularity":
            expect(self.page).to_have_url(re.compile("orderby=popularity"))
            expect(self.sort_dropdown).to_have_value("popularity")
