#!/bin/bash

echo "==================================="
echo "Django Static Files Project Setup"
echo "==================================="
echo ""

echo "Step 1: Installing dependencies..."
pip install -r requirements.txt
echo ""

echo "Step 2: Creating sample image..."
python create_image.py
echo ""

echo "Step 3: Running Django development server..."
echo ""
echo "The website will be available at: http://127.0.0.1:8000/"
echo "Press Ctrl+C to stop the server."
echo ""
python manage.py runserver
