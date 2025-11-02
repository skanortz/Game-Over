# Installation Guide

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Installation Steps

### 1. Install Dependencies

The steganography tool requires the Pillow library for image processing.

**Option A: Using pip**
```bash
pip install -r requirements.txt
```

**Option B: Direct installation**
```bash
pip install Pillow
```

**Option C: Using pip3 (if pip points to Python 2)**
```bash
pip3 install Pillow
```

**Option D: Using Python module**
```bash
python -m pip install Pillow
# or
python3 -m pip install Pillow
```

### 2. Verify Installation

Run the test suite to verify everything is working:

```bash
python test_steganography.py
```

You should see output indicating all tests passed.

### 3. Create Sample Image (Optional)

Generate a sample image for testing:

```bash
cd examples
python create_sample.py
```

## Quick Start

### Encode a Message

```bash
# First, you need an image file (PNG, JPG, etc.)
# Then hide a message in it:
python cli.py encode -i input.png -o output.png -m "Your secret message"
```

### Decode a Message

```bash
python cli.py decode -i output.png
```

## Troubleshooting

### "No module named 'PIL'"

This means Pillow is not installed. Install it using one of the methods above.

### "pip: command not found"

Try using `pip3` instead of `pip`, or use `python -m pip` or `python3 -m pip`.

### Permission Denied

On Linux/Mac, you might need to use `sudo`:
```bash
sudo pip install Pillow
```

Or install for your user only:
```bash
pip install --user Pillow
```

### Virtual Environment (Recommended)

For a clean installation, use a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Platform-Specific Notes

### Linux

You might need to install Python development headers:

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install python3-pip python3-dev
pip3 install Pillow
```

**Fedora/RHEL:**
```bash
sudo dnf install python3-pip python3-devel
pip3 install Pillow
```

### macOS

Python 3 should come with pip. If not:
```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3
brew install python3

# Install Pillow
pip3 install Pillow
```

### Windows

1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Open Command Prompt and run:
```cmd
pip install Pillow
```

## Verifying Your Installation

After installation, verify everything works:

```bash
# Check Python version
python --version

# Check if Pillow is installed
python -c "from PIL import Image; print('Pillow is installed!')"

# Run the test suite
python test_steganography.py
```

## Next Steps

Once installed, check out:
- `README.md` - Full documentation
- `examples/example_usage.py` - Usage examples
- `cli.py --help` - CLI help

## Getting Help

If you encounter issues:
1. Check that Python 3.6+ is installed: `python --version`
2. Verify Pillow is installed: `pip list | grep -i pillow`
3. Try running in a virtual environment
4. Check the error messages carefully

For more help, refer to:
- [Pillow Documentation](https://pillow.readthedocs.io/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)
