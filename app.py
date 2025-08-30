from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '12345678',
    'database': 'store'
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

@app.route('/')
def index():
    """Display all items"""
    connection = get_db_connection()
    if connection is None:
        flash('Database connection failed', 'error')
        return render_template('index.html', items=[])
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM items ORDER BY id")
        items = cursor.fetchall()
        cursor.close()
        connection.close()
        return render_template('index.html', items=items)
    except Error as e:
        flash(f'Error fetching items: {e}', 'error')
        return render_template('index.html', items=[])

@app.route('/add', methods=['GET', 'POST'])
def add_item():
    """Add a new item"""
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = request.form['price']
        quantity = request.form['quantity']
        
        if not name or not category or not price or not quantity:
            flash('All fields are required', 'error')
            return render_template('add.html')
        
        try:
            price = float(price)
            quantity = int(quantity)
        except ValueError:
            flash('Price must be a number and quantity must be an integer', 'error')
            return render_template('add.html')
        
        connection = get_db_connection()
        if connection is None:
            flash('Database connection failed', 'error')
            return render_template('add.html')
        
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO items (name, category, price, quantity) VALUES (%s, %s, %s, %s)",
                (name, category, price, quantity)
            )
            connection.commit()
            cursor.close()
            connection.close()
            flash('Item added successfully!', 'success')
            return redirect(url_for('index'))
        except Error as e:
            flash(f'Error adding item: {e}', 'error')
            return render_template('add.html')
    
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_item(id):
    """Edit an existing item"""
    connection = get_db_connection()
    if connection is None:
        flash('Database connection failed', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = request.form['price']
        quantity = request.form['quantity']
        
        if not name or not category or not price or not quantity:
            flash('All fields are required', 'error')
            return redirect(url_for('edit_item', id=id))
        
        try:
            price = float(price)
            quantity = int(quantity)
        except ValueError:
            flash('Price must be a number and quantity must be an integer', 'error')
            return redirect(url_for('edit_item', id=id))
        
        try:
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE items SET name = %s, category = %s, price = %s, quantity = %s WHERE id = %s",
                (name, category, price, quantity, id)
            )
            connection.commit()
            cursor.close()
            connection.close()
            flash('Item updated successfully!', 'success')
            return redirect(url_for('index'))
        except Error as e:
            flash(f'Error updating item: {e}', 'error')
            return redirect(url_for('edit_item', id=id))
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM items WHERE id = %s", (id,))
        item = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if item is None:
            flash('Item not found', 'error')
            return redirect(url_for('index'))
        
        return render_template('edit.html', item=item)
    except Error as e:
        flash(f'Error fetching item: {e}', 'error')
        return redirect(url_for('index'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete_item(id):
    """Delete an item"""
    connection = get_db_connection()
    if connection is None:
        flash('Database connection failed', 'error')
        return redirect(url_for('index'))
    
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM items WHERE id = %s", (id,))
        connection.commit()
        cursor.close()
        connection.close()
        flash('Item deleted successfully!', 'success')
    except Error as e:
        flash(f'Error deleting item: {e}', 'error')
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
