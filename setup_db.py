import psycopg2
from psycopg2 import sql
import getpass

# Get the postgres password
password = getpass.getpass("Enter PostgreSQL 'postgres' user password: ")

# Connect to the default postgres database to create a new database
conn = psycopg2.connect(
    dbname='postgres',
    user='postgres',
    password=password,
    host='localhost',
    port='5432'
)

# Set autocommit to True to allow CREATE DATABASE
conn.autocommit = True
cursor = conn.cursor()

try:
    # Drop database if it exists (optional, for clean setup)
    cursor.execute("DROP DATABASE IF EXISTS django1_db;")
    print("✓ Dropped existing database (if any)")
    
    # Create the new database
    cursor.execute("CREATE DATABASE django1_db;")
    print("✓ Created database: django1_db")
    
    # Connect to the new database
    conn.close()
    
    conn = psycopg2.connect(
        dbname='django1_db',
        user='postgres',
        password='postgres',
        host='localhost',
        port='5432'
    )
    cursor = conn.cursor()
    
    # Grant all privileges to postgres user (usually not needed but included for completeness)
    cursor.execute("GRANT ALL PRIVILEGES ON DATABASE django1_db TO postgres;")
    print("✓ Granted privileges to postgres user")
    
    cursor.close()
    conn.close()
    
    print("\n✓ Database setup complete!")
    print("You can now run migrations:")
    print("  python manage.py makemigrations")
    print("  python manage.py migrate")

except psycopg2.Error as e:
    print(f"✗ Error: {e}")
finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()
