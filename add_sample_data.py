import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from myapp.models import User, Author, Book

# Clear existing data (optional)
# User.objects.all().delete()
# Author.objects.all().delete()
# Book.objects.all().delete()

# Add sample users
print("Adding sample users...")
user1, created = User.objects.get_or_create(
    email='john@example.com',
    defaults={'name': 'John Doe', 'birth_date': date(1990, 5, 15)}
)
print(f"User: {user1.name} - {'Created' if created else 'Already exists'}")

user2, created = User.objects.get_or_create(
    email='jane@example.com',
    defaults={'name': 'Jane Smith', 'birth_date': date(1995, 8, 22)}
)
print(f"User: {user2.name} - {'Created' if created else 'Already exists'}")

user3, created = User.objects.get_or_create(
    email='bob@example.com',
    defaults={'name': 'Bob Johnson', 'birth_date': date(1988, 3, 10)}
)
print(f"User: {user3.name} - {'Created' if created else 'Already exists'}")

# Add sample authors
print("\nAdding sample authors...")
author1, created = Author.objects.get_or_create(
    email='tolkien@example.com',
    defaults={'name': 'J.R.R. Tolkien', 'birth_date': date(1892, 1, 3)}
)
print(f"Author: {author1.name} - {'Created' if created else 'Already exists'}")

author2, created = Author.objects.get_or_create(
    email='asimov@example.com',
    defaults={'name': 'Isaac Asimov', 'birth_date': date(1920, 1, 2)}
)
print(f"Author: {author2.name} - {'Created' if created else 'Already exists'}")

author3, created = Author.objects.get_or_create(
    email='rowling@example.com',
    defaults={'name': 'J.K. Rowling', 'birth_date': date(1965, 7, 31)}
)
print(f"Author: {author3.name} - {'Created' if created else 'Already exists'}")

# Add sample books
print("\nAdding sample books...")
book1, created = Book.objects.get_or_create(
    isbn='9780547928227',
    defaults={
        'title': 'The Hobbit',
        'author': author1,
        'publication_date': date(1937, 9, 21),
        'price': 12.99
    }
)
print(f"Book: {book1.title} - {'Created' if created else 'Already exists'}")

book2, created = Book.objects.get_or_create(
    isbn='9780765326355',
    defaults={
        'title': 'Foundation',
        'author': author2,
        'publication_date': date(1951, 6, 1),
        'price': 15.99
    }
)
print(f"Book: {book2.title} - {'Created' if created else 'Already exists'}")

book3, created = Book.objects.get_or_create(
    isbn='9780439708180',
    defaults={
        'title': 'Harry Potter and the Philosopher\'s Stone',
        'author': author3,
        'publication_date': date(1997, 6, 26),
        'price': 14.99
    }
)
print(f"Book: {book3.title} - {'Created' if created else 'Already exists'}")

book4, created = Book.objects.get_or_create(
    isbn='9780547928682',
    defaults={
        'title': 'The Lord of the Rings',
        'author': author1,
        'publication_date': date(1954, 7, 29),
        'price': 18.99
    }
)
print(f"Book: {book4.title} - {'Created' if created else 'Already exists'}")

print("\n✓ Sample data added successfully!")
