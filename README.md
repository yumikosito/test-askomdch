# E-commerce Testing Project

This project contains automated tests for an e-commerce website using Behavior Driven Development (BDD) approach.

## Project Structure

```
├── features/
│   ├── pages/           # Page Object Models
│   │   ├── cart_page.py
│   │   ├── checkout_page.py
│   │   ├── login_page.py
│   │   ├── product_page.py
│   │   └── profile_page.py
│   ├── steps/           # Step Definitions
│   │   ├── cart_steps.py
│   │   ├── checkout_steps.py
│   │   ├── filters_steps.py
│   │   ├── login_steps.py
│   │   ├── products_steps.py
│   │   └── profile_steps.py
│   ├── cart.feature     # Feature files containing test scenarios
│   ├── checkout.feature
│   ├── filters.feature
│   ├── login.feature
│   ├── products.feature
│   ├── profile.feature
│   ├── register.feature
│   ├── config.py        # Configuration settings
│   └── environment.py   # Test environment setup
├── reports/             # Test execution reports
│   ├── allure-report/
│   └── allure-results/
└── videos/              # Test execution videos
    ├── all/            # Videos for all test runs
    └── failures/       # Videos of failed test runs
```

## Technologies Used

- **Python**: Primary programming language
- **Behave**: BDD framework for Python
- **Playwright**: Browser automation tool
- **Allure**: Test reporting framework

## Features

### 1. Shopping Cart Management
- Add items to cart
- Remove items from cart
- Update item quantities
- Verify price calculations

### 2. Product Search & Discovery
- Search with keywords
- Filter products by category
- Sort products by price
- Combine multiple filters

### 3. Product Details & Information
- View product details
- See customer reviews
- Product variants and stock information
- Review submission system

### 4. User Authentication
- Login functionality
- Password reset
- Logout functionality
- Invalid credentials handling

### 5. User Registration
- New account registration
- Duplicate credentials validation
- Input validation

### 6. User Account Management
- Profile information updates
- Address management
- Payment methods
- Email preferences

### 7. Checkout Process
- Payment method selection
- Address validation
- Coupon code handling
- Shipping options

## Expected Test Failures

The following tests are designed to fail as part of negative testing:

### Filters
- **Search with valid keywords**: "Handbag" search fails because it only finds one result and opens the product details

### Products
- **Product size variants**: Fails because size selection is not available
- **Product color variants**: Fails because color selection is not available
- **Product stock information**: Fails because stock information is not displayed
- **Publish a valid new review**: May fail intermittently depending on website response

### Profile
- **Failed update profile information**: First attempt fails as it requires First and Last name
- **Add or Edit a valid address**: Shipping address fails due to missing phone number field
- **Delete saved address**: Fails because delete option is not available
- **Save payment method**: Fails because the feature is not available
- **Update email preferences**: Fails because the feature is not available

### Checkout
- **Select shipping option**: Fails because shipping options are not available

## Use Cases and Test Cases

### Shopping Cart
**User Story**: As a customer, I want to manage items in my shopping cart so that I can review and modify my intended purchases before checkout.

1. **Adding Products to Cart**
   - Add single product to cart
   - Add multiple products to cart (Anchor bracelet, Blue denim shorts)
   - Verify products appear in cart

2. **Managing Cart Items**
   - Remove items from cart
   - Update item quantities
   - Verify price calculations and subtotals

### Product Search
**User Story**: As a customer, I want to easily find products using various search and filter options so that I can quickly locate items I'm interested in.

1. **Basic Search**
   - Search for existing products (jeans, bracelet)
   - Search for non-existent products
   - Handle empty search results

2. **Product Filtering**
   - Filter by category (Women, Men, Accessories)
   - Sort products (price low to high, high to low, popularity)
   - Combine category and sorting filters

### Product Details
**User Story**: As a customer, I want to view detailed product information and reviews so that I can make informed purchasing decisions.

1. **Viewing Product Information**
   - View basic product details
   - Access product descriptions
   - View product images

2. **Product Reviews**
   - View existing customer reviews
   - Submit new product review
   - Handle invalid review submissions (missing stars, comment, name, email)

3. **Product Variants**
   - Check size options (negative test)
   - Check color options (negative test)
   - View stock information (negative test)

### User Authentication
**User Story**: As a customer, I want to securely access my account and recover my password if needed so that I can manage my profile and orders safely.

1. **Login Functionality**
   - Login with valid credentials
   - Handle empty login inputs
   - Handle invalid credentials
   - Process logout

2. **Password Recovery**
   - Request password reset with valid username/email
   - Handle invalid reset requests
   - Handle empty reset requests

### User Registration
**User Story**: As a visitor, I want to create an account easily so that I can track my orders and save my preferences.

1. **New Account Creation**
   - Register with valid details
   - Handle duplicate username/email
   - Validate empty registration fields

### Profile Management
**User Story**: As a registered customer, I want to manage my profile information and addresses so that I can keep my account current and checkout efficiently.

1. **Profile Information**
   - Update profile details (First name, Last name, Display name, Email)
   - Handle first-time profile updates
   - Verify profile changes

2. **Address Management**
   - Add/Edit billing address
   - Add/Edit shipping address (negative test)
   - Delete saved addresses (negative test)

3. **Account Settings**
   - Save payment methods (negative test)
   - Update email preferences (negative test)

### Checkout
**User Story**: As a customer, I want a smooth checkout process so that I can complete my purchase quickly and securely.

1. **Payment Processing**
   - Select payment methods (Direct bank transfer, Cash on delivery)
   - Validate billing information
   - Handle shipping options (negative test)

2. **Order Validation**
   - Validate ZIP codes
   - Process coupon codes
   - Review order details

## Running Tests

### Test Execution
To run all tests in the specified order:
```bash
behave
```

To run a specific feature file:
```bash
behave features/login.feature
```


### Allure Reporting
The project uses Allure for test reporting. Follow these steps to generate and view reports:

Generate the report:
```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

View the report:
```bash
allure open reports/allure-report
```

## Video Recording

All test executions are recorded with the following features:
- Full HD resolution (1280x720)
- Captures all steps including the final state
- Videos stored in videos/all directory
- Failed test videos copied to videos/failures directory with "FAILED_" prefix
- Network requests completion verification
- 2-second delay to ensure final state capture
