# Store Item Tracker - Flask Web Application

A simple Flask web application for tracking store items with full CRUD (Create, Read, Update, Delete) operations connected to a MySQL database.

## Features

- **Create**: Add new items with name, category, price, and quantity
- **Read**: View all items in a clean table format
- **Update**: Edit existing items
- **Delete**: Remove items with confirmation
- **Database**: MySQL database with proper schema and sample data

## Prerequisites

- Python 3.7 or higher
- MySQL Server
- pip (Python package installer)

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL Database:**
   - Start your MySQL server
   - Open MySQL command line or a MySQL client
   - Run the SQL script to create the database and tables:
   ```bash
   mysql -u root -p < database_schema.sql
   ```

4. **Configure Database Connection:**
   - Open `app.py`
   - Update the `DB_CONFIG` dictionary with your MySQL credentials:
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'user': 'your_username',
       'password': 'your_password',
       'database': 'store'
   }
   ```

## Usage

1. **Start the Flask application:**
   ```bash
   python app.py
   ```

2. **Open your web browser and navigate to:**
   ```
   http://localhost:5000
   ```

3. **Use the application:**
   - View all items on the main page
   - Click "Add New Item" to create new items
   - Click "Edit" to modify existing items
   - Click "Delete" to remove items

## Project Structure

```
flask/
├── app.py                 # Main Flask application
├── database_schema.sql    # MySQL database schema and sample data
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── templates/            # HTML templates
    ├── base.html         # Base template with common layout
    ├── index.html        # Main page showing all items
    ├── add.html          # Form to add new items
    └── edit.html         # Form to edit existing items
```

## Database Schema

The application uses a single `items` table with the following structure:

- `id`: Auto-incrementing primary key
- `name`: Item name (VARCHAR)
- `category`: Item category (VARCHAR)
- `price`: Item price (DECIMAL)
- `quantity`: Item quantity (INT)
- `created_at`: Timestamp when item was created
- `updated_at`: Timestamp when item was last updated

## Sample Data

The database comes pre-populated with sample items:
- Laptop (Electronics)
- Mouse (Electronics)
- Notebook (Office Supplies)
- Pen (Office Supplies)
- Coffee Mug (Kitchen)
- Desk Chair (Furniture)

## Troubleshooting

1. **Database Connection Error:**
   - Ensure MySQL server is running
   - Verify database credentials in `app.py`
   - Check if the `store_db` database exists

2. **Import Error:**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`

3. **Port Already in Use:**
   - Change the port in `app.py` or stop other applications using port 5000

## Security Notes

- Change the `secret_key` in `app.py` for production use
- Use environment variables for database credentials in production
- Implement proper authentication and authorization for production use

## License

This project is open source and available under the MIT License.
