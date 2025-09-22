from behave import given, when, then
from features.config import BASE_URL
from pages.filters_page import FiltersPage
from playwright.sync_api import Page, expect

@given('I am on the Store page')
def step_impl(context):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.navigate_to_store(BASE_URL)

    except Exception as e:
        print(f"Error navigating to Store page: {e}")
        raise

@when('I enter "{product}" in the search bar')
def step_impl(context, product):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.search_product(product)
    except Exception as e:
        print(f"Error performing product search: {e}")
        raise

@then('I should see search results containing "{product}"')
def step_impl(context, product):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.verify_search_results(product)

    except Exception as e:
        print(f"Error verifying search results: {e}")
        raise

@then('I should see a message saying "No products found"')
def step_impl(context):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.verify_no_products_message()

    except Exception as e:
        print(f"Error verifying no products message: {e}")
        raise

@when('I select "{category}" from category filter')
def step_impl(context, category):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.select_category(category)

    except Exception as e:
        print(f"Error selecting category filter: {e}")
        raise



@when('I select "{sort}" from sort dropdown')
def step_impl(context, sort):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.select_sort_option(sort)

    except Exception as e:
        print(f"Error selecting sort option: {e}")
        raise

@then('products should be displayed by "{sort}"')
def step_impl(context, sort):
    try:
        context.filters_page = FiltersPage(context.page)
        context.filters_page.select_sort_option(sort)

    except Exception as e:
        print(f"Error verifying product sorting: {e}")
        raise

@then('all displayed products should belong to "{category}" category')
def step_impl(context, category):
    try:
        category_elements = context.page.locator(".ast-woo-product-category").filter(has_text=category)
        category_capitalized = category.capitalize()
        expect(context.page.locator("h1.woocommerce-products-header__title")).to_have_text(category_capitalized)
        assert category_elements.count() > 0, f"No products found with category '{category}'"
    except Exception as e:
        print(f"Error verifying product categories: {e}")
        raise