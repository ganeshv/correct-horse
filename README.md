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

- **Custom Format (`-f`)**: Specify your own format string. You can use category names (e.g., `size`, `noun`) and numbers (e.g., `3` for a 3-digit random number).
  ```bash
  $ ./correct-horse -f "size-size-material-noun-3"
  dwarf-long-carbon-twig-043
  ```


