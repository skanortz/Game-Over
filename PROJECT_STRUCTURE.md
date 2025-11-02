# Project Structure

```
steganography/
├── README.md                    # Main documentation
├── QUICKSTART.md               # Quick start guide
├── INSTALL.md                  # Installation instructions
├── PROJECT_STRUCTURE.md        # This file
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore patterns
│
├── steganography.py            # Core steganography library
│   ├── encode_message()        # Hide message in image
│   ├── decode_message()        # Extract message from image
│   ├── get_max_message_size()  # Calculate image capacity
│   └── SteganographyError      # Custom exception class
│
├── cli.py                      # Command-line interface
│   ├── encode command          # CLI encode functionality
│   ├── decode command          # CLI decode functionality
│   └── info command            # CLI info functionality
│
├── test_steganography.py       # Test suite
│
└── examples/                   # Example scripts and samples
    ├── create_sample.py        # Generate sample image
    └── example_usage.py        # Usage examples
```

## File Descriptions

### Core Files

**steganography.py**
- Main library implementing LSB steganography
- Handles encoding and decoding of messages
- Provides capacity calculation
- Error handling with custom exceptions

**cli.py**
- Command-line interface for the tool
- Three main commands: encode, decode, info
- Argument parsing and user-friendly output
- File and string input support

### Documentation

**README.md**
- Comprehensive documentation
- Feature overview
- API reference
- Usage examples
- Security considerations

**QUICKSTART.md**
- 5-minute getting started guide
- Step-by-step instructions
- Common commands reference

**INSTALL.md**
- Detailed installation instructions
- Platform-specific notes
- Troubleshooting guide
- Virtual environment setup

**PROJECT_STRUCTURE.md**
- This file
- Project organization overview
- File descriptions

### Testing & Examples

**test_steganography.py**
- Automated test suite
- Import verification
- Functional tests
- Syntax validation

**examples/create_sample.py**
- Generates a colorful sample image
- Used for testing and demonstrations
- Creates 800x600 PNG with geometric shapes

**examples/example_usage.py**
- Demonstrates library usage
- Multiple example scenarios
- Shows best practices

### Configuration

**requirements.txt**
- Python package dependencies
- Currently only requires Pillow

**.gitignore**
- Git ignore patterns
- Excludes generated files
- Python cache files
- IDE configurations

## Module Dependencies

```
steganography.py
├── PIL (Pillow)
│   ├── Image
│   └── (image processing)
└── os (standard library)

cli.py
├── steganography (local)
├── argparse (standard library)
├── sys (standard library)
└── os (standard library)

examples/create_sample.py
├── PIL (Pillow)
│   ├── Image
│   └── ImageDraw
└── random (standard library)

examples/example_usage.py
├── steganography (local)
└── sys (standard library)
```

## Usage Flow

```
User Input
    ↓
cli.py (Command-line interface)
    ↓
steganography.py (Core library)
    ↓
PIL/Pillow (Image processing)
    ↓
Output (Encoded/Decoded image or message)
```

## Key Features by File

### steganography.py
- ✓ LSB encoding algorithm
- ✓ Message delimiter handling
- ✓ Capacity calculation
- ✓ Error handling
- ✓ RGB conversion support

### cli.py
- ✓ Encode from string or file
- ✓ Decode to screen or file
- ✓ Image capacity info
- ✓ Size checking before encoding
- ✓ User-friendly output

### examples/
- ✓ Sample image generation
- ✓ Basic encoding/decoding
- ✓ Long message handling
- ✓ File-based messages

## Development Workflow

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Run tests**: `python test_steganography.py`
3. **Create sample**: `cd examples && python create_sample.py`
4. **Try examples**: `python example_usage.py`
5. **Use CLI**: `python cli.py encode/decode/info`

## Extension Points

The project can be extended by:
- Adding encryption before encoding
- Supporting more image formats
- Implementing different steganography techniques
- Adding GUI interface
- Batch processing support
- Compression before encoding
- Password protection

## Code Quality

- ✓ Docstrings for all functions
- ✓ Type hints in function signatures
- ✓ Error handling with custom exceptions
- ✓ Clear variable naming
- ✓ Modular design
- ✓ Separation of concerns (library vs CLI)

## Testing Strategy

1. **Import tests**: Verify module loading
2. **Syntax tests**: Python compilation
3. **Functional tests**: Encode/decode verification
4. **CLI tests**: Command-line interface validation
5. **Capacity tests**: Size calculation accuracy

## Security Notes

- Messages are NOT encrypted, only hidden
- LSB steganography is detectable by steganalysis
- Combine with encryption for sensitive data
- Use PNG format to preserve hidden data
- JPEG compression destroys hidden messages
