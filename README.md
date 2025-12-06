Django newsportal
==================
A news portal web application built with Django framework.

Features
--------
- User authentication (registration, login, logout)
- CRUD operations for news articles
- Categorization of news articles
- Search functionality
- Responsive design using Bootstrap
- Api created with Django REST Framework
- Admin panel for managing users and articles
- Pagination for news articles
- Commenting system for articles
- Tags for articles
- Image upload for articles
Installation
------------
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/newsportal.git
   ```
2. Navigate to the project directory:
   ```
    cd newsportal
    ``` 
3. Create a virtual environment:
    ```
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```
4. Install the required packages:

    ```
    pip install -r requirements.txt
    ```
5. Apply migrations:
    ```
    python manage.py migrate
    ```
6. Create a superuser:
    ```
    python manage.py createsuperuser
    ```
7. Run the development server:
    ```
    python manage.py runserver
    ```
8. Open your web browser and go to `http://127.0.0.1:8000/` to see the application in action.
Usage
-----
- Register a new user account or log in with existing credentials.
- Create, edit, and delete news articles from the dashboard.
- Browse news articles by category or use the search bar to find specific articles. 
- Admin users can manage users and articles from the Django admin panel at `http://127.0.0.1:8000/admin/`.
Contributing
------------
Contributions are welcome! Please fork the repository and create a pull request with your changes.
License
-------