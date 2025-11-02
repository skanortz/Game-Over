# Quick Start Guide

Get started with steganography in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install Pillow
```

## Step 2: Create a Test Image

```bash
cd examples
python create_sample.py
cd ..
```

## Step 3: Hide a Message

```bash
python cli.py encode -i examples/sample.png -o secret.png -m "This is my secret message!"
```

Output:
```
Encoding message into examples/sample.png...
✓ Message successfully hidden in secret.png
Message length: 27 characters
```

## Step 4: Extract the Message

```bash
python cli.py decode -i secret.png
```

Output:
```
Decoding message from secret.png...

==================================================
DECODED MESSAGE:
==================================================
This is my secret message!
==================================================
Message length: 27 characters
```

## That's It! 🎉

You've successfully hidden and extracted a secret message!

## What's Next?

### Hide Longer Messages

```bash
# Create a text file with your message
echo "This is a much longer secret message that spans multiple lines.
It can contain any text you want to hide.
Perfect for secret notes!" > message.txt

# Encode it
python cli.py encode -i examples/sample.png -o secret2.png -f message.txt
```

### Check Image Capacity

```bash
python cli.py info -i examples/sample.png
```

### Use in Your Python Code

```python
from steganography import encode_message, decode_message

# Hide a message
encode_message('input.png', 'Secret!', 'output.png')

# Extract it
message = decode_message('output.png')
print(message)  # Output: Secret!
```

## Tips

1. **Always use PNG** for encoded images (JPEG will destroy hidden data)
2. **Keep the original** image if you want to encode multiple messages
3. **Check capacity first** for large messages:
   ```bash
   python cli.py info -i your_image.png
   ```

## Common Commands

```bash
# Encode with message
python cli.py encode -i input.png -o output.png -m "message"

# Encode from file
python cli.py encode -i input.png -o output.png -f message.txt

# Decode to screen
python cli.py decode -i encoded.png

# Decode to file
python cli.py decode -i encoded.png -o output.txt

# Check capacity
python cli.py info -i image.png

# Get help
python cli.py --help
python cli.py encode --help
```

## Examples

Run the example scripts:

```bash
cd examples
python example_usage.py
```

## Need More Help?

- Read the full documentation: `README.md`
- Installation guide: `INSTALL.md`
- Run tests: `python test_steganography.py`

Happy hiding! 🔐
