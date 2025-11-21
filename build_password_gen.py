import json
import random

def generate_script():
    with open('password-wordlists.json', 'r') as f:
        wordlists = json.load(f)

    script_content = f"""#!/usr/bin/env python3
import random
import argparse
import sys

wordlists = {json.dumps(wordlists, indent=4)}

def get_random_word(category, used_words):
    if category not in wordlists:
        raise ValueError(f"Unknown category: {{category}}")
    
    available = [w for w in wordlists[category] if w not in used_words]
    if not available:
        # Fallback if we run out of unique words
        available = wordlists[category]
    
    word = random.choice(available)
    used_words.add(word)
    return word

def generate_password(format_str):
    parts = []
    used_words = set()
    
    items = format_str.split('-')
    
    for item in items:
        if item in wordlists:
            parts.append(get_random_word(item, used_words))
        elif item.isdigit():
            n = int(item)
            if n > 0:
                digits = ''.join(str(random.randint(0, 9)) for _ in range(n))
                parts.append(digits)
        else:
            # Treat unknown items as literals if they are not categories
            parts.append(item)

    return "-".join(parts).lower()

def main():
    parser = argparse.ArgumentParser(description='Generate a random password.')
    parser.add_argument('-s', '--short', action='store_true', help='Short format: size-color-material-noun')
    parser.add_argument('-l', '--long', action='store_true', help='Long format: use all categories')
    parser.add_argument('-f', '--format', type=str, help='Custom format string (e.g. size-size-material-noun-3)')
    
    args = parser.parse_args()
    
    # Default format
    fmt = "opinion-size-color-material-noun"
    
    if args.short:
        fmt = "size-color-material-noun"
    elif args.long:
        # Use all categories available in the JSON
        fmt = "-".join(list(wordlists.keys()))
    
    if args.format:
        fmt = args.format
        
    try:
        print(generate_password(fmt))
    except Exception as e:
        print(f"Error: {{e}}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
"""

    with open('correct-horse', 'w') as f:
        f.write(script_content)
    
    # Make the script executable
    import os
    os.chmod('correct-horse', 0o755)

if __name__ == "__main__":
    generate_script()
