"""
Dot-Dash Decoder
Decodes encrypted strings (using . and _ characters) into all possible plaintext decodings.
Uses Morse code encoding scheme.
"""

# Morse code mapping for A-Z
MORSE_CODE = {
    'A': '.-',   'B': '-...', 'C': '-.-.', 'D': '-..',  'E': '.',
    'F': '..-.', 'G': '--.',  'H': '....', 'I': '..',   'J': '.---',
    'K': '-.-',  'L': '.-..', 'M': '--',   'N': '-.',   'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',  'S': '...',  'T': '-',
    'U': '..-',  'V': '...-', 'W': '.--',  'X': '-..-', 'Y': '-.--',
    'Z': '--..'
}

# Reverse mapping: code -> letter
CODE_TO_LETTER = {v: k for k, v in MORSE_CODE.items()}


def decode(encrypted_string):
    """
    Decode an encrypted string into all possible plaintext decodings.
    
    Args:
        encrypted_string: String containing only . and _ characters
        
    Returns:
        List of all possible decoded strings in alphabetical order
    """
    # Convert _ to - for Morse code processing
    morse_string = encrypted_string.replace('_', '-')
    
    if not morse_string:
        return ['']
    
    results = []
    
    def backtrack(index, current_word):
        """
        Recursive backtracking to find all possible decodings.
        
        Args:
            index: Current position in the encrypted string
            current_word: Currently built word (list of characters)
        """
        # Base case: we've processed the entire string
        if index == len(morse_string):
            results.append(''.join(current_word))
            return
        
        # Try all possible codes starting from current index
        for code, letter in CODE_TO_LETTER.items():
            code_len = len(code)
            # Check if we can fit this code at current position
            if index + code_len <= len(morse_string):
                if morse_string[index:index + code_len] == code:
                    # Recursively continue decoding
                    current_word.append(letter)
                    backtrack(index + code_len, current_word)
                    current_word.pop()  # Backtrack
    
    backtrack(0, [])
    
    # Sort results alphabetically
    results.sort()
    return results


def decode_api(encrypted_string):
    """
    API-friendly wrapper for decode function.
    Handles input validation and error cases.
    """
    # Validate input: only . and _ characters
    if not all(c in '._' for c in encrypted_string):
        return {'error': 'Invalid input: string must contain only . and _ characters'}
    
    try:
        decodings = decode(encrypted_string)
        return {
            'input': encrypted_string,
            'count': len(decodings),
            'decodings': decodings
        }
    except Exception as e:
        return {'error': str(e)}


if __name__ == '__main__':
    # Example usage
    test_cases = [
        '.-',
        '.-...',
        '.-..',
        '...---...'
    ]
    
    for test in test_cases:
        print(f"\nInput: {test}")
        results = decode(test)
        print(f"Found {len(results)} decodings:")
        for result in results:
            print(f"  {result}")
