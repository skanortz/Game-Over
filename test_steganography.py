#!/usr/bin/env python3
"""
Test script for steganography functionality
This script tests the core functions without requiring a pre-existing image
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    try:
        from steganography import encode_message, decode_message, get_max_message_size, SteganographyError
        print("✓ steganography module imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Failed to import steganography module: {e}")
        return False

def test_with_pil():
    """Test steganography with PIL if available"""
    try:
        from PIL import Image, ImageDraw
        print("\n✓ PIL/Pillow is available")
        
        # Create a simple test image
        print("\nCreating test image...")
        img = Image.new('RGB', (100, 100), color='blue')
        draw = ImageDraw.Draw(img)
        draw.rectangle([25, 25, 75, 75], fill='red')
        img.save('test_image.png', 'PNG')
        print("✓ Test image created: test_image.png")
        
        # Test encoding
        from steganography import encode_message, decode_message, get_max_message_size
        
        print("\nTesting encoding...")
        test_message = "Hello, this is a secret message!"
        
        # Check capacity
        max_size = get_max_message_size('test_image.png')
        print(f"✓ Image capacity: {max_size} bytes")
        print(f"  Message size: {len(test_message)} bytes")
        
        # Encode
        encode_message('test_image.png', test_message, 'test_encoded.png')
        print("✓ Message encoded successfully")
        
        # Decode
        print("\nTesting decoding...")
        decoded_message = decode_message('test_encoded.png')
        print(f"✓ Message decoded: '{decoded_message}'")
        
        # Verify
        print("\nVerifying...")
        if decoded_message == test_message:
            print("✓ SUCCESS: Messages match!")
            return True
        else:
            print("✗ FAILED: Messages don't match")
            print(f"  Expected: '{test_message}'")
            print(f"  Got: '{decoded_message}'")
            return False
            
    except ImportError:
        print("\n⚠ PIL/Pillow is not installed")
        print("  To run full tests, install it with: pip install Pillow")
        return None

def test_cli_help():
    """Test if CLI script is accessible"""
    print("\nTesting CLI...")
    if os.path.exists('cli.py'):
        print("✓ cli.py exists")
        return True
    else:
        print("✗ cli.py not found")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("Steganography Tool - Test Suite")
    print("="*60)
    
    results = []
    
    # Test imports
    results.append(("Import Test", test_imports()))
    
    # Test CLI
    results.append(("CLI Test", test_cli_help()))
    
    # Test with PIL
    pil_result = test_with_pil()
    if pil_result is not None:
        results.append(("Functional Test", pil_result))
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed} passed, {failed} failed")
    
    if pil_result is None:
        print("\n⚠ Note: Full functional tests require Pillow to be installed")
        print("  Install with: pip install Pillow")
    
    return failed == 0

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
