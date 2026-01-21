from PIL import Image, ImageDraw, ImageFont
import os

def create_icon():
    """Create a custom icon for the Password Generator"""
    
    # Create a 256x256 image with transparent background
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a shield shape (password security theme)
    shield_color = (108, 142, 191)  # Blue color matching our app
    
    # Shield outline
    shield_points = [
        (size//2, 20),      # Top center
        (size-30, 60),      # Top right
        (size-30, 150),     # Mid right
        (size//2, size-30), # Bottom center
        (30, 150),          # Mid left
        (30, 60),           # Top left
    ]
    draw.polygon(shield_points, fill=shield_color, outline=(70, 100, 150), width=4)
    
    # Draw a lock symbol in the center
    lock_color = (255, 255, 255)
    
    # Lock body (rectangle)
    lock_x = size//2 - 30
    lock_y = size//2 - 10
    lock_w = 60
    lock_h = 40
    draw.rectangle([lock_x, lock_y, lock_x + lock_w, lock_y + lock_h], 
                   fill=lock_color, outline=(200, 200, 200), width=2)
    
    # Lock shackle (semicircle)
    shackle_x = size//2 - 20
    shackle_y = lock_y - 25
    shackle_w = 40
    shackle_h = 35
    draw.arc([shackle_x, shackle_y, shackle_x + shackle_w, shackle_y + shackle_h],
             start=0, end=180, fill=lock_color, width=8)
    
    # Save as ICO file with multiple sizes
    icon_path = "password_icon.ico"
    
    # Create multiple sizes for the icon
    sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    icon_images = []
    
    for icon_size in sizes:
        resized = img.resize(icon_size, Image.Resampling.LANCZOS)
        icon_images.append(resized)
    
    # Save as .ico file
    icon_images[0].save(icon_path, format='ICO', sizes=[(img.width, img.height) for img in icon_images])
    
    print(f"✅ Icon created: {icon_path}")
    return icon_path

if __name__ == "__main__":
    try:
        create_icon()
    except ImportError:
        print("Installing PIL/Pillow...")
        import subprocess
        subprocess.run(["pip", "install", "Pillow"], check=True)
        create_icon()