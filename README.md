# Flask Product Search Application

This project is a Flask web application that allows users to search for products using a simple search feature. It utilizes SQLite as the database to store product information and includes security measures to prevent SQL injection.

## Project Structure

```
flask-app
├── app
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── security.py
│   ├── templates
│   │   ├── base.html
│   │   └── search.html
│   └── static
│       └── style.css
├── config.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd flask-app
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Set up the database:**
   - Ensure SQLite is installed.
   - Run the application to create the database and tables:
     ```
     python -m app
     ```

## Usage

- Start the Flask application:
  ```
  flask run
  ```

- Open your web browser and navigate to `http://127.0.0.1:5000/` to access the application.

## Features

- **Product Search:** Users can search for products using a search form.
- **Secure Queries:** The application uses parameterized queries to prevent SQL injection.
- **Error Handling:** Displays error messages for invalid queries.

## Security Measures

- The application implements security best practices, including the use of parameterized queries in the `security.py` file to mitigate SQL injection risks.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.