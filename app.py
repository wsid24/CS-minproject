from flask import Flask, request, render_template, g
import sqlite3

app = Flask(__name__)
DATABASE = 'database.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    with app.app_context():
        db = get_db()
        db.executescript('''
            DROP TABLE IF EXISTS products;
            DROP TABLE IF EXISTS users;
            DROP TABLE IF EXISTS orders;
            
            CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, category TEXT, price REAL, stock INTEGER, description TEXT);
            CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT);
            CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER, product_id INTEGER, quantity INTEGER, total REAL);
            
            INSERT INTO products (name, category, price, stock, description) VALUES 
                ('Laptop', 'Electronics', 999.99, 10, 'A fast laptop'),
                ('Phone', 'Electronics', 599.99, 20, 'A modern smartphone'),
                ('Desk', 'Furniture', 199.99, 5, 'Wooden desk'),
                ('Chair', 'Furniture', 89.99, 15, 'Ergonomic chair'),
                ('T-Shirt', 'Apparel', 19.99, 50, 'Cotton t-shirt'),
                ('Jeans', 'Apparel', 49.99, 30, 'Blue denim jeans'),
                ('Apple', 'Grocery', 0.99, 100, 'Fresh red apple'),
                ('Milk', 'Grocery', 2.49, 40, 'Whole milk'),
                ('Book', 'Media', 14.99, 25, 'Sci-Fi novel'),
                ('Movie', 'Media', 9.99, 30, 'Action movie on Blu-ray');
                
            INSERT INTO users (username, password, role) VALUES 
                ('admin', 'adminpass', 'admin'),
                ('alice', 'alicepass', 'user'),
                ('bob', 'bobpass', 'user');
                
            INSERT INTO orders (user_id, product_id, quantity, total) VALUES 
                (2, 1, 1, 999.99),
                (3, 3, 2, 399.98),
                (2, 7, 5, 4.95);
        ''')
        db.commit()

@app.route('/')
def index():
    return render_template('search.html', endpoint='/search', title='Search')

@app.route('/search')
def search():
    category = request.args.get('category', '')
    query = f"SELECT * FROM products WHERE category = '{category}'"
    results = []
    error = None
    
    try:
        db = get_db()
        cur = db.execute(query)
        results = cur.fetchall()
    except Exception as e:
        error = str(e)
        
    return render_template('search.html', query=query, results=results, error=error, endpoint='/search', title='Vulnerable Search')

@app.route('/secure-search')
def secure_search():
    category = request.args.get('category', '')
    query = "SELECT * FROM products WHERE category = ?"
    results = []
    error = None
    
    try:
        db = get_db()
        cur = db.execute(query, (category,))
        results = cur.fetchall()
    except Exception as e:
        error = str(e)
        
    display_query = query.replace('?', f"'{category}'")
    return render_template('search.html', query=display_query, results=results, error=error, endpoint='/secure-search', title='Secure Search')

if __name__ == '__main__':
    app.run(debug=True, port=8000)
