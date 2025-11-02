#!/usr/bin/env python3
"""
Example usage of the steganography library
"""

import sys
sys.path.insert(0, '..')

from steganography import encode_message, decode_message, get_max_message_size, SteganographyError


def example_basic():
    """Basic encode and decode example"""
    print("="*60)
    print("Example 1: Basic Encoding and Decoding")
    print("="*60)
    
    input_image = "sample.png"
    output_image = "encoded.png"
    secret_message = "This is a secret message hidden in the image!"
    
    try:
        # Check capacity
        max_size = get_max_message_size(input_image)
        print(f"\nImage capacity: {max_size} bytes")
        print(f"Message size: {len(secret_message)} bytes")
        
        # Encode
        print(f"\nEncoding message into {input_image}...")
        encode_message(input_image, secret_message, output_image)
        print(f"✓ Message hidden in {output_image}")
        
        # Decode
        print(f"\nDecoding message from {output_image}...")
        decoded = decode_message(output_image)
        print(f"✓ Decoded message: '{decoded}'")
        
        # Verify
        if decoded == secret_message:
            print("\n✓ SUCCESS: Original and decoded messages match!")
        else:
            print("\n✗ ERROR: Messages don't match!")
            
    except SteganographyError as e:
        print(f"Error: {e}")


def example_long_message():
    """Example with a longer message"""
    print("\n" + "="*60)
    print("Example 2: Longer Message")
    print("="*60)
    
    input_image = "sample.png"
    output_image = "encoded_long.png"
    
    long_message = """
    Steganography is the practice of concealing messages or information 
    within other non-secret text or data. The advantage of steganography 
    over cryptography alone is that the intended secret message does not 
    attract attention to itself as an object of scrutiny.
    
    This technique has been used throughout history, from invisible inks 
    to digital watermarking in modern times.
    """
    
    try:
        print(f"\nMessage length: {len(long_message)} characters")
        
        # Encode
        encode_message(input_image, long_message, output_image)
        print(f"✓ Long message hidden in {output_image}")
        
        # Decode
        decoded = decode_message(output_image)
        print(f"✓ Message decoded successfully")
        print(f"First 100 characters: {decoded[:100]}...")
        
    except SteganographyError as e:
        print(f"Error: {e}")


def example_file_message():
    """Example encoding a message from a file"""
    print("\n" + "="*60)
    print("Example 3: Message from File")
    print("="*60)
    
    # Create a sample message file
    message_file = "secret_message.txt"
    with open(message_file, 'w') as f:
        f.write("This message was loaded from a file!\n")
        f.write("It can contain multiple lines.\n")
        f.write("Perfect for longer secret messages.")
    
    print(f"✓ Created {message_file}")
    
    # Read and encode
    with open(message_file, 'r') as f:
        message = f.read()
    
    try:
        encode_message("sample.png", message, "encoded_from_file.png")
        print(f"✓ Message from file encoded")
        
        # Decode and verify
        decoded = decode_message("encoded_from_file.png")
        print(f"✓ Decoded message:\n{decoded}")
        
    except SteganographyError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("\nSteganography Library - Example Usage\n")
    
    try:
        example_basic()
        example_long_message()
        example_file_message()
        
        print("\n" + "="*60)
        print("All examples completed!")
        print("="*60)
        
    except FileNotFoundError:
        print("\nError: sample.png not found!")
        print("Please run create_sample.py first to generate a sample image.")
        print("Command: python create_sample.py")
