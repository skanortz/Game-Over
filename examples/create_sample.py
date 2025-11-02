#!/usr/bin/env python3
"""
Script to create a sample image for steganography testing.
Run this after installing dependencies: pip install Pillow
"""

from PIL import Image, ImageDraw
import random

def create_sample_image():
    """Create a colorful sample image for testing"""
    width, height = 800, 600
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw colorful gradient background
    for y in range(height):
        r = int(100 + (155 * y / height))
        g = int(150 - (50 * y / height))
        b = int(200 - (100 * y / height))
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    # Draw some geometric shapes
    draw.ellipse([50, 50, 250, 250], fill=(255, 200, 100), outline=(0, 0, 0), width=3)
    draw.rectangle([300, 100, 500, 300], fill=(100, 200, 255), outline=(0, 0, 0), width=3)
    draw.polygon([(600, 100), (750, 200), (650, 300), (550, 200)], 
                 fill=(255, 150, 200), outline=(0, 0, 0), width=3)
    
    # Add some random dots
    for _ in range(100):
        x = random.randint(0, width)
        y = random.randint(0, height)
        draw.ellipse([x-3, y-3, x+3, y+3], fill=(255, 255, 255))
    
    img.save('sample.png', 'PNG')
    print('✓ Sample image created: sample.png')
    print(f'  Dimensions: {width}x{height}')
    print(f'  Format: PNG')

if __name__ == '__main__':
    try:
        create_sample_image()
    except ImportError:
        print("Error: Pillow is not installed.")
        print("Please run: pip install Pillow")
        exit(1)
