# correct-horse

A flexible, secure, and memorable password generator based on the "correct horse battery staple" concept.

## The Royal Order of Adjectives

English adjectives generally follow a specific order: opinion, size, age, shape, color, origin, material, purpose, and noun. `correct-horse` uses a subset of these categories to generate natural-sounding phrases.

## Usage

Build the script:
```bash
make
```

Run the generator:
```bash
./correct-horse [OPTIONS]
```

### Options

- **Default**: Generates a password with the format `opinion-size-color-material-noun`.
  ```bash
  $ ./correct-horse
  sharp-tall-planed-ochre-vellum-parking-carpet
  ```

- **Short (`-s`)**: Generates a shorter password with the format `size-color-material-noun`.
  ```bash
  $ ./correct-horse -s
  mighty-lime-canvas-clip
  ```

- **Long (`-l`)**: Uses all available categories in the wordlist.
  ```bash
  $ ./correct-horse -l
  mad-large-fused-moss-ruby-packing-cube
  ```

- **Custom Format (`-f`)**: Specify your own format string.
  - **Categories**: Use names like `size`, `noun`, `color`.
  - **Random Numbers**: Use a number (e.g., `3`) to insert that many random digits.
  - **Custom Text**: Any text that isn't a category or number is treated as a literal string.
  ```bash
  $ ./correct-horse -f "my-noun-is-color-99"
  my-table-is-blue-99
  ```

## Choosing the Right Password

- **Short (`-s`)**: Ideal for temporary codes, internal device names, or low-risk accounts where typing speed is prioritized over maximum entropy.
- **Default**: A balanced choice for standard web accounts. Provides high entropy while remaining easy to memorize and type.
- **Long (`-l`)**: Recommended for master passwords (e.g., password managers), disk encryption keys, or critical infrastructure.
- **Custom (`-f`)**: Useful for specific site requirements (e.g., "must end in a number") or creating personalized mnemonic structures.

## Security Disclaimer

While this tool generates high-entropy passphrases based on randomized word lists, "strength" is relative to your threat model.

- **Avoid Predictability**: Using static words (literals) in custom formats reduces entropy.
- **Randomness**: The security relies on the random selection of words.
- **Usage**: Always evaluate whether the generated password meets the specific security requirements of the system you are securing.