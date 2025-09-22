from behave import given, when, then
from playwright.sync_api import expect
from pages.product_page import ProductPage
from features.config import BASE_URL


@given('I click on a product named "{product}"')
def step_impl(context, product):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.navigate_to_product(product)

    except Exception as e:
        print(f"Error clicking product {product}: {e}")
        raise

@then('I should be on the product details page and see the product name "{product}"')
def step_impl(context, product):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_product_title(product)

    except Exception as e:
        print("Error verifying product details page: {e}")
        raise


@then('I should see the product description')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_product_description()


    except Exception as e:
        print(f"Error verifying product description: {e}")
        raise

@then('I should see product images')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_product_images()

    except Exception as e:
        print(f"Error verifying product images: {e}")
        raise

@when('I go to the reviews section')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.go_to_reviews()

    except Exception as e:
        print(f"Error scrolling to reviews: {e}")
        raise

@then('I should see customer reviews if available')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_reviews_section()

    except:
        no_reviews = context.page.get_by_text("There are no reviews yet")
        expect(no_reviews).to_be_visible()


@then('I should see a size selection dropdown')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_size_dropdown()

    except Exception as e:
        print(f"Error verifying size selection: {e}")
        raise

@then('I should see size variant options')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_size_options()

    except Exception as e:
        print(f"Error verifying size options: {e}")
        raise

@then('I should see a color selection option')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_color_selection()

    except Exception as e:
        print(f"Error verifying color selection: {e}")
        raise

@then('I should see stock availability information')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.verify_stock_status()

    except Exception as e:
        print(f"Error verifying stock information: {e}")
        raise

@when('I fill the form for a new review with valid options')
def step_impl(context):
    try:
        context.product_page = ProductPage(context.page)
        context.product_page.review(
            rating = 5,
            comment = "This is a test review comment 4" ,
            author = "Test Reviewer 2",
            email = "test2_2@example.com",
        )
        context.page.wait_for_load_state("networkidle")
        submit_button = context.page.locator('input[type="submit"]')
        submit_button.wait_for(state="visible", timeout=5000)
        submit_button.click()
    except Exception as e:
        print(f"Error filling review form: {e}")
        raise

@then('I should see the comment published')
def step_impl(context):
    try:
        success_message = context.page.locator(".comment_container")
        expect(success_message).to_be_visible()

        rating_element = context.page.locator(".star-rating")
        expect(rating_element).to_have_attribute("aria-label", "Rated 5 out of 5")
        expect(context.page.locator(".description")).to_have_text("This is a test review comment")
        
    except Exception as e:
        print(f"Error verifying published comment: {e}")
        raise

@when('I leave the new review form "{input}" empty')
def step_impl(context, input):
    context.product_page = ProductPage(context.page)
    try:
        if(input == 'stars'):
            context.product_page.review(
                rating = None,
                comment = "This is a test review comment" ,
                author = "Test Reviewer",
                email = "test@example.com",
            )
        elif(input == 'comment'):
            context.product_page.review(
                rating = 4,
                comment = "" ,
                author = "Test Reviewer",
                email = "test@example.com",
            )
        elif(input == 'author'):
            context.product_page.review(
                rating = 4,
                comment = "This is a test review comment" ,
                author = "",
                email = "test@example.com",
            )
        elif(input == 'email'):
            context.product_page.review(
                rating = 4,
                comment = "This is a test review comment" ,
                author = "Test Reviewer",
                email = "",
            )
        
        elif(input == 'all'):
            context.product_page.review(
                rating = None,
                comment = "" ,
                author = "",
                email = "",
            )
        context.page.wait_for_load_state("networkidle")

    except Exception as e:
        print(f"Error submitting review form: {e}")
        raise

@then('I should see a error "{message}"')
def step_impl(context, message):
    try:
        error = context.page.get_by_text(message)
        expect(error).to_be_visible()
    except Exception as e:
        print(f"Error verifying error message: {e}")
        raise


@then('I should see a browser validation error for "{field}"')
def step_impl(context, field):
    try:
        if field == "stars" or field == "all":
            reviews_tab = context.page.get_by_role("tab", name="Reviews")
            if reviews_tab.is_visible():
                reviews_tab.click()
                context.page.wait_for_load_state("networkidle")
            
            dialog_message = None
            
            def handle_dialog(dialog):
                nonlocal dialog_message
                dialog_message = dialog.message
                dialog.accept()
            
            context.page.once("dialog", handle_dialog)
            
            submit_button = context.page.locator('input[type="submit"]')
            submit_button.wait_for(state="visible", timeout=5000)
            submit_button.click()
            
            context.page.wait_for_load_state("networkidle")
            context.page.wait_for_timeout(1000) 
            
            assert dialog_message is not None, "No dialog was shown"
            assert dialog_message == "Please select a rating", \
                f"Expected 'Please select a rating', got '{dialog_message}'"
        else:
            if field == "comment":
                element = context.page.locator("#comment")
            elif field == "name":
                element = context.page.locator("#author")
            elif field == "email":
                element = context.page.locator("#email")
            else:
                raise ValueError(f"Unknown field: {field}")
                
            context.page.locator('input[type="submit"]').click()
            validation_message = element.evaluate("el => el.validationMessage")
            assert "Please fill" in validation_message or "required" in validation_message.lower()
    except Exception as e:
        print(f"Error handling validation for {field}: {e}")
        raise
