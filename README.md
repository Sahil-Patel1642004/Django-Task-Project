# MyProject - E-commerce Django Application

## Description

MyProject is a Django-based e-commerce web application that allows users to browse products, manage a shopping cart and wishlist, place orders, and contact the site administrators. It features user authentication, product categorization, search functionality, and order tracking.

## Features

- **User Authentication**: Registration, login, and logout functionality.
- **Product Management**: Display products with categories, images, and descriptions.
- **Shopping Cart**: Add, remove, and update quantities of products in the cart.
- **Wishlist**: Save favorite products for later.
- **Order Placement**: Checkout process with shipping details and payment options.
- **Order Tracking**: View order status and history.
- **Search**: Search products by name or description.
- **Contact Form**: Submit inquiries or messages.
- **Pagination**: Paginated product listings in the shop.
- **Responsive Design**: Uses Bootstrap for mobile-friendly UI.

## Installation

### Prerequisites

- Python 3.x
- MySQL Server
- Git

### Steps

1. **Clone the Repository**:
   ```
   git remote add origin https://github.com/Sahil-Patel1642004/Django-Task-Project.git
   cd MyProject
   ```

2. **Create a Virtual Environment** (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   Since there's no `requirements.txt` file, install Django manually:
   ```
   pip install django
   ```
   Also, install MySQL connector if needed:
   ```
   pip install mysqlclient
   ```

4. **Set Up the Database**:
   - Create a MySQL database named `krst`.
   - Update `MyProject/settings.py` with your MySQL credentials (username, password, etc.).
   - Run migrations:
     ```
     python manage.py makemigrations
     python manage.py migrate
     ```

5. **Collect Static Files**:
   ```
   python manage.py collectstatic
   ```

6. **Run the Development Server**:
   ```
   python manage.py runserver
   ```
   Access the application at `http://localhost:8000`.

## Usage

- **Home Page**: View featured products.
- **Shop**: Browse all products with pagination.
- **Search**: Use the search bar to find products.
- **Product Details**: Click on a product to view details.
- **Categories**: Filter products by category.
- **Cart**: Add products to cart, adjust quantities, and proceed to checkout.
- **Wishlist**: Add/remove products from wishlist.
- **Checkout**: Fill in shipping and payment details to place an order.
- **Contact**: Submit a contact form.

## Project Structure

- `MyProject/`: Main Django project settings.
- `MyApp/`: Django app containing models, views, URLs, etc.
- `template/`: HTML templates.
- `static/`: CSS, JS, images, and other static files.
- `media/`: Uploaded product images.

## Technologies Used

- **Backend**: Django 5.1.1
- **Database**: MySQL
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Other**: Django ORM, Django Templates


## Contact

For questions or support, please use the contact form on the website or email [your-email@example.com].
