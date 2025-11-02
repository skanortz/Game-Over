# Steganography Tool

A Python-based steganography tool that hides and extracts text messages in images using the LSB (Least Significant Bit) technique.

## 🔐 What is Steganography?

Steganography is the practice of concealing messages or information within other non-secret data. Unlike cryptography, which makes a message unreadable, steganography hides the very existence of the message. This tool uses the LSB technique to hide text messages in image files without visibly altering the image.

## ✨ Features

- **Hide Messages**: Embed secret text messages into PNG images
- **Extract Messages**: Retrieve hidden messages from encoded images
- **Capacity Check**: Calculate maximum message size for any image
- **CLI Interface**: Easy-to-use command-line interface
- **Library API**: Use as a Python library in your own projects
- **Lossless**: Uses PNG format to preserve hidden data
- **Visual Integrity**: Images appear unchanged to the human eye

## 📋 Requirements

- Python 3.6+
- Pillow (PIL Fork)

## 🚀 Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

Or install Pillow directly:

```bash
pip install Pillow
```

## 💻 Usage

### Command-Line Interface

The CLI provides three main commands: `encode`, `decode`, and `info`.

#### Encode a Message

Hide a message in an image:

```bash
python cli.py encode -i input.png -o output.png -m "Your secret message"
```

Hide a message from a text file:

```bash
python cli.py encode -i input.png -o output.png -f message.txt
```

Check if a message fits before encoding:

```bash
python cli.py encode -i input.png -o output.png -m "Your message" --check-size
```

#### Decode a Message

Extract a hidden message from an image:

```bash
python cli.py decode -i encoded.png
```

Save the decoded message to a file:

```bash
python cli.py decode -i encoded.png -o decoded.txt
```

#### Get Image Information

Check the maximum message capacity of an image:

```bash
python cli.py info -i image.png
```

### Python Library

Use the steganography module in your own Python scripts:

```python
from steganography import encode_message, decode_message, get_max_message_size

# Encode a message
encode_message('input.png', 'Secret message', 'output.png')

# Decode a message
message = decode_message('output.png')
print(message)

# Check capacity
max_bytes = get_max_message_size('input.png')
print(f"Max capacity: {max_bytes} bytes")
```

## 📚 Examples

The `examples/` directory contains sample scripts:

1. **create_sample.py** - Creates a sample image for testing
2. **example_usage.py** - Demonstrates various usage patterns

Run the examples:

```bash
cd examples
python create_sample.py
python example_usage.py
```

## 🔬 How It Works

### LSB (Least Significant Bit) Technique

The tool uses the LSB steganography technique:

1. **Encoding**:
   - Converts the message to binary
   - Replaces the least significant bit of each color channel (R, G, B) in the image pixels
   - Adds a delimiter (`<<<END>>>`) to mark the end of the message
   - Saves as PNG to preserve the hidden data

2. **Decoding**:
   - Extracts the least significant bit from each color channel
   - Reconstructs the binary message
   - Converts binary to text and finds the delimiter
   - Returns the original message

### Why LSB?

- **Invisible Changes**: Modifying the LSB changes pixel values by at most 1, imperceptible to human eyes
- **High Capacity**: Can hide approximately (width × height × 3) / 8 bytes
- **Simple & Effective**: Easy to implement and reliable

## 📊 Capacity Calculation

Maximum message capacity depends on image dimensions:

```
Max Bytes = (Width × Height × 3) / 8
```

Example capacities:
- 800×600 image: ~180 KB
- 1920×1080 image: ~777 KB
- 4000×3000 image: ~4.5 MB

## ⚠️ Important Notes

1. **Use PNG Format**: Always use PNG for encoded images. JPEG compression will destroy hidden data.
2. **Original Image**: Keep the original image if you need to encode multiple messages.
3. **Security**: This tool provides obscurity, not encryption. For sensitive data, encrypt the message first.
4. **File Size**: Encoded images may be slightly larger due to PNG compression characteristics.

## 🛠️ API Reference

### `encode_message(image_path, message, output_path)`

Encodes a message into an image.

**Parameters:**
- `image_path` (str): Path to input image
- `message` (str): Text message to hide
- `output_path` (str): Path for output image

**Returns:** `bool` - True if successful

**Raises:** `SteganographyError` if encoding fails

### `decode_message(image_path)`

Decodes a hidden message from an image.

**Parameters:**
- `image_path` (str): Path to encoded image

**Returns:** `str` - The decoded message

**Raises:** `SteganographyError` if decoding fails

### `get_max_message_size(image_path)`

Calculates maximum message capacity.

**Parameters:**
- `image_path` (str): Path to image

**Returns:** `int` - Maximum bytes that can be hidden

## 🐛 Error Handling

The tool provides clear error messages:

- **Message too large**: Message exceeds image capacity
- **File not found**: Image file doesn't exist
- **No valid message**: Image doesn't contain a hidden message
- **Invalid format**: Image format not supported

## 🔒 Security Considerations

- **Not Encryption**: Steganography hides data but doesn't encrypt it
- **Combine with Encryption**: For sensitive data, encrypt before hiding
- **Metadata**: Remove EXIF data if needed for additional privacy
- **Detection**: Advanced steganalysis tools can detect LSB steganography

## 📝 License

This project is open source and available for educational and personal use.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📖 Further Reading

- [Steganography on Wikipedia](https://en.wikipedia.org/wiki/Steganography)
- [LSB Steganography Explained](https://en.wikipedia.org/wiki/Bit_numbering#Least_significant_bit)
- [Digital Image Processing](https://en.wikipedia.org/wiki/Digital_image_processing)

## 🎯 Use Cases

- **Privacy**: Hide personal notes in photos
- **Education**: Learn about steganography and image processing
- **Digital Watermarking**: Embed copyright information
- **Secure Communication**: Send hidden messages (combine with encryption)
- **CTF Challenges**: Create or solve steganography puzzles

---

**Note**: This tool is for educational purposes. Always respect privacy laws and regulations when using steganography techniques.
