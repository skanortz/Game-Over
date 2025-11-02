#!/usr/bin/env python3
"""
Steganography CLI - Command-line interface for hiding and extracting messages in images
"""

import argparse
import sys
import os
from steganography import encode_message, decode_message, get_max_message_size, SteganographyError


def encode_command(args):
    """Handle the encode command"""
    try:
        # Read message from file or argument
        if args.message_file:
            with open(args.message_file, 'r', encoding='utf-8') as f:
                message = f.read()
        else:
            message = args.message
        
        if not message:
            print("Error: No message provided", file=sys.stderr)
            return 1
        
        # Check max size if requested
        if args.check_size:
            max_size = get_max_message_size(args.input)
            print(f"Maximum message size: {max_size} bytes")
            print(f"Your message size: {len(message.encode('utf-8'))} bytes")
            if len(message.encode('utf-8')) > max_size:
                print("Warning: Message is too large for this image!")
                return 1
            return 0
        
        # Encode the message
        print(f"Encoding message into {args.input}...")
        encode_message(args.input, message, args.output)
        print(f"✓ Message successfully hidden in {args.output}")
        print(f"Message length: {len(message)} characters")
        
        return 0
        
    except SteganographyError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print(f"Error: File not found - {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


def decode_command(args):
    """Handle the decode command"""
    try:
        print(f"Decoding message from {args.input}...")
        message = decode_message(args.input)
        
        # Output to file or stdout
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(message)
            print(f"✓ Message extracted and saved to {args.output}")
        else:
            print("\n" + "="*50)
            print("DECODED MESSAGE:")
            print("="*50)
            print(message)
            print("="*50)
        
        print(f"Message length: {len(message)} characters")
        
        return 0
        
    except SteganographyError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


def info_command(args):
    """Handle the info command"""
    try:
        max_size = get_max_message_size(args.input)
        print(f"Image: {args.input}")
        print(f"Maximum message capacity: {max_size} bytes ({max_size // 1024} KB)")
        
        return 0
        
    except SteganographyError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Steganography tool - Hide and extract messages in images',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Encode a message
  python cli.py encode -i input.png -o output.png -m "Secret message"
  
  # Encode from file
  python cli.py encode -i input.png -o output.png -f message.txt
  
  # Decode a message
  python cli.py decode -i encoded.png
  
  # Decode to file
  python cli.py decode -i encoded.png -o decoded.txt
  
  # Check image capacity
  python cli.py info -i image.png
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Encode command
    encode_parser = subparsers.add_parser('encode', help='Hide a message in an image')
    encode_parser.add_argument('-i', '--input', required=True, help='Input image file')
    encode_parser.add_argument('-o', '--output', required=True, help='Output image file')
    encode_parser.add_argument('-m', '--message', help='Message to hide')
    encode_parser.add_argument('-f', '--message-file', help='File containing message to hide')
    encode_parser.add_argument('-c', '--check-size', action='store_true', 
                              help='Check if message fits without encoding')
    
    # Decode command
    decode_parser = subparsers.add_parser('decode', help='Extract a hidden message from an image')
    decode_parser.add_argument('-i', '--input', required=True, help='Input image file with hidden message')
    decode_parser.add_argument('-o', '--output', help='Output file for decoded message (optional)')
    
    # Info command
    info_parser = subparsers.add_parser('info', help='Get information about image capacity')
    info_parser.add_argument('-i', '--input', required=True, help='Input image file')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    # Route to appropriate command handler
    if args.command == 'encode':
        return encode_command(args)
    elif args.command == 'decode':
        return decode_command(args)
    elif args.command == 'info':
        return info_command(args)
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
