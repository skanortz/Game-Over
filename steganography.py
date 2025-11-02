"""
Steganography Library - LSB (Least Significant Bit) Implementation
Hides and extracts text messages in images using the LSB technique.
"""

from PIL import Image
import os


class SteganographyError(Exception):
    """Custom exception for steganography operations"""
    pass


def encode_message(image_path, message, output_path):
    """
    Encode a text message into an image using LSB steganography.
    
    Args:
        image_path (str): Path to the input image
        message (str): Text message to hide
        output_path (str): Path to save the output image
        
    Returns:
        bool: True if encoding was successful
        
    Raises:
        SteganographyError: If encoding fails
    """
    try:
        # Open the image
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Get image dimensions
        width, height = img.size
        max_bytes = (width * height * 3) // 8
        
        # Add delimiter to mark end of message
        message_with_delimiter = message + "<<<END>>>"
        message_bytes = message_with_delimiter.encode('utf-8')
        
        # Check if message fits in the image
        if len(message_bytes) > max_bytes:
            raise SteganographyError(
                f"Message too large. Maximum size: {max_bytes} bytes, "
                f"Message size: {len(message_bytes)} bytes"
            )
        
        # Convert message to binary
        binary_message = ''.join(format(byte, '08b') for byte in message_bytes)
        
        # Load pixel data
        pixels = list(img.getdata())
        new_pixels = []
        
        binary_index = 0
        
        for pixel in pixels:
            new_pixel = list(pixel)
            
            # Modify each color channel (R, G, B)
            for i in range(3):
                if binary_index < len(binary_message):
                    # Replace LSB with message bit
                    new_pixel[i] = (new_pixel[i] & 0xFE) | int(binary_message[binary_index])
                    binary_index += 1
            
            new_pixels.append(tuple(new_pixel))
        
        # Create new image with modified pixels
        encoded_img = Image.new(img.mode, img.size)
        encoded_img.putdata(new_pixels)
        
        # Save the image
        encoded_img.save(output_path, 'PNG')
        
        return True
        
    except FileNotFoundError:
        raise SteganographyError(f"Image file not found: {image_path}")
    except Exception as e:
        raise SteganographyError(f"Encoding failed: {str(e)}")


def decode_message(image_path):
    """
    Decode a hidden message from an image using LSB steganography.
    
    Args:
        image_path (str): Path to the image containing hidden message
        
    Returns:
        str: The decoded message
        
    Raises:
        SteganographyError: If decoding fails
    """
    try:
        # Open the image
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Load pixel data
        pixels = list(img.getdata())
        
        # Extract binary data from LSBs
        binary_data = ''
        
        for pixel in pixels:
            for i in range(3):  # R, G, B channels
                binary_data += str(pixel[i] & 1)
        
        # Convert binary to bytes
        all_bytes = []
        for i in range(0, len(binary_data), 8):
            byte = binary_data[i:i+8]
            if len(byte) == 8:
                all_bytes.append(int(byte, 2))
        
        # Convert bytes to string
        decoded_message = bytes(all_bytes).decode('utf-8', errors='ignore')
        
        # Find the delimiter
        delimiter = "<<<END>>>"
        if delimiter in decoded_message:
            decoded_message = decoded_message.split(delimiter)[0]
        else:
            raise SteganographyError("No valid message found in image")
        
        return decoded_message
        
    except FileNotFoundError:
        raise SteganographyError(f"Image file not found: {image_path}")
    except Exception as e:
        raise SteganographyError(f"Decoding failed: {str(e)}")


def get_max_message_size(image_path):
    """
    Calculate the maximum message size that can be hidden in an image.
    
    Args:
        image_path (str): Path to the image
        
    Returns:
        int: Maximum message size in bytes
    """
    try:
        img = Image.open(image_path)
        width, height = img.size
        # 3 bits per pixel (RGB), 8 bits per byte, minus delimiter
        max_bytes = (width * height * 3) // 8 - len("<<<END>>>")
        return max_bytes
    except Exception as e:
        raise SteganographyError(f"Failed to calculate max size: {str(e)}")


if __name__ == "__main__":
    print("Steganography Library")
    print("Use cli.py for command-line interface")
