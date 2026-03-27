from django.shortcuts import render
from django.http import HttpResponse
from .models import User, Author, Book

def home(request):
    users = User.objects.all()
    authors = Author.objects.all()
    books = Book.objects.all()
    context = {
        'users': users,
        'authors': authors,
        'books': books,
    }
    return render(request, 'index.html', context)
