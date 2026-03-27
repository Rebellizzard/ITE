# Django Static Files Project

This is a complete Django project demonstrating how to load and serve static files (CSS, images) with a beautifully designed website.

## Project Structure

```
PYTHON/
├── manage.py                          # Django management script
├── create_image.py                    # Script to generate sample image
├── README.md                          # This file
├── myproject/                         # Django project folder
│   ├── __init__.py
│   ├── settings.py                    # Django settings (includes static files config)
│   ├── urls.py                        # Project URL configuration
│   └── wsgi.py                        # WSGI application
└── myapp/                             # Django app
    ├── __init__.py
    ├── views.py                       # View to render home page
    ├── urls.py                        # App URL configuration
    ├── static/                        # Static files folder
    │   ├── css/
    │   │   └── style.css              # External CSS stylesheet
    │   └── images/
    │       └── sample-image.jpg       # Sample image (needs to be created)
    └── templates/
        └── index.html                 # HTML template

```

## Features Implemented

✓ **Static Files Setup**: Properly configured Django static files in settings.py
✓ **External CSS**: All styling done in `myapp/static/css/style.css`
✓ **Image Loading**: Image served from static files using `{% static %}` template tag
✓ **Centered Elements**: Heading and image centered using CSS Flexbox
✓ **Hover Effects**: 
  - Image: Scales and rotates on hover
  - Heading: Changes color and scales on hover
✓ **Button Styling**: Color change and elevation effect on hover
✓ **No Dynamic Content**: All content is static, no loops or database queries

## Setup Instructions

### 1. Install Django

```bash
pip install django
```

### 2. Create Sample Image

The project includes a script to generate a sample image:

```bash
python create_image.py
```

Or, you can place any image named `sample-image.jpg` in the `myapp/static/images/` folder.

### 3. Run the Development Server

```bash
python manage.py runserver
```

The website will be available at: `http://127.0.0.1:8000/`

### 4. Collect Static Files (for production)

```bash
python manage.py collectstatic
```

## CSS Features

The external stylesheet includes:
- **Gradient Background**: Purple-to-blue gradient
- **Card Design**: White container with shadow
- **Typography**: Professional fonts and sizing
- **Hover Transitions**: Smooth animations on hover
- **Responsive Design**: Works on different screen sizes

## HTML Template

The `index.html` uses Django's template syntax:
- `{% load static %}` - Loads the static files template tag
- `{% static 'css/style.css' %}` - Links to external CSS
- `{% static 'images/sample-image.jpg' %}` - Links to static image

## Browser View

When you visit the website, you'll see:
1. A beautiful centered heading with hover effect
2. A centered image (hosted as a static file) with zoom and rotate effect on hover
3. A styled button that changes color when hovered
4. All styling from the external CSS file

## Customization

- **Change Colors**: Edit `myapp/static/css/style.css` and modify the color values
- **Replace Image**: Place your own image in `myapp/static/images/` and preserve the name
- **Modify Text**: Edit the text in `myapp/templates/index.html`
- **Add More Pages**: Create new HTML files in `templates/` and add views + URLs

## Important Notes

1. Django automatically serves static files in development mode (`DEBUG = True`)
2. In production, you need to run `collectstatic` and serve static files with a web server
3. The `{% static %}` template tag ensures URLs are correct regardless of configuration
4. The project uses SQLite database by default (not used in this static-only example)

## Troubleshooting

**Images not loading?**
- Ensure `create_image.py` was run to create the image file
- Check that `myapp/static/images/sample-image.jpg` exists
- Verify `DEBUG = True` in settings.py

**CSS not applying?**
- Clear your browser cache (Ctrl+Shift+Delete)
- Ensure `myapp/static/css/style.css` exists
- Check the filename in the HTML template matches exactly

**URL errors?**
- Make sure you're using `{% load static %}` at the top of your HTML
- Use `{% static 'path/to/file' %}` syntax for all static files

Enjoy your Django static files setup!
