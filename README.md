# Dot-Dash Decoder

A web application that decodes encrypted strings using a dot-dash encoding scheme (Morse code) and displays all possible valid plaintext decodings in alphabetical order.

## Features

- Decodes encrypted strings containing only `.` (dot) and `_` (dash) characters
- Generates all possible valid plaintext decodings using Morse code mapping
- Displays results in alphabetical (lexicographical) order
- Beautiful, modern web interface
- Real-time decoding with visual feedback

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Enter an encrypted string (e.g., `.-...` or `.-..`) and click "Decode"

## Example

- Input: `.-`
- Output: `A`, `ET` (sorted alphabetically)

## Encoding Scheme

The application uses standard Morse code encoding:
- A = `.-`
- B = `-...`
- C = `-.-.`
- etc.

Note: The input uses `_` for dash, which is converted to `-` internally for Morse code processing.

## Technical Details

- Backend: Python with Flask
- Frontend: HTML, CSS, JavaScript
- Algorithm: Recursive backtracking to find all possible decodings
- Results are sorted alphabetically before display
