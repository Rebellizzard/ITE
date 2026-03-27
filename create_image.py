"""
Script to generate a sample image for the Django static files project.
Run this script to create the sample-image.jpg file in myapp/static/images/
"""

import sys
import os

try:
    from PIL import Image, ImageDraw

    # Create images directory if it doesn't exist
    os.makedirs('myapp/static/images', exist_ok=True)

    # Create a simple image with gradient
    width, height = 600, 400
    image = Image.new('RGB', (width, height), color=(102, 126, 234))
    draw = ImageDraw.Draw(image, 'RGBA')

    # Draw gradient effect
    for y in range(height):
        # Calculate color gradient from blue to purple
        r = int(102 + (118 - 102) * (y / height))
        g = int(126 + (75 - 126) * (y / height))
        b = int(234 + (162 - 234) * (y / height))
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Add some text
    try:
        draw.text((150, 150), "Django", fill=(255, 255, 255))
        draw.text((150, 200), "Static Files", fill=(255, 255, 255))
    except:
        pass

    # Save the image
    image.save('myapp/static/images/sample-image.jpg')
    print("✓ Image created successfully at: myapp/static/images/sample-image.jpg")

except ImportError:
    print("PIL (Pillow) is not installed. Installing it...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow"])
    print("Please run this script again.")
except Exception as e:
    print(f"Error creating image: {e}")
    print("You can use any image file and rename it to 'sample-image.jpg' in the myapp/static/images/ folder")
