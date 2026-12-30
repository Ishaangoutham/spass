# spass

A lightweight CLI password strength checker and secure password generator built with Python's standard library.

## Features (v3.0)
- **Secure Password Generator:** Creates 16-character passwords guaranteed to include at least one uppercase letter, lowercase letter, digit, and punctuation mark, shuffled with `secrets.SystemRandom`.
- **Strength Checker:** Validates passwords against a 10-character minimum and enforces all four character categories.
- **Common Password Wordlist Check:** Performs a case-insensitive O(1) `set` lookup against the NCSC 100k most-used passwords list, with a `FileNotFoundError` fallback if the wordlist file isn't present.
- **Pattern Detection & Entropy Penalties:** Flags repeated characters (via `re`), forward/reverse alphabetical and numeric sequences, and keyboard walks (`qwerty`, `asdfgh`, `zxcvbn`), reducing the entropy score by `7` bits for one issue or `15` bits for both.
- **Entropy-Based Scoring:** Estimates brute-force resistance in bits (rounded to 2 decimal places) using `E = L × log2(R)`.

## How It Works

### Entropy Formula
Password strength is calculated in bits of entropy:

`E = L × log2(R)`

- **L** is the password length.
- **R** is the character pool size (`26` for lowercase, `26` for uppercase, `10` for digits, `32` for punctuation — `94` total when all four categories are present).
- **Penalties:** Subtracted before rating if weak patterns are found (`-7` bits for either repeated characters *or* a sequence/keyboard walk; `-15` bits if both are detected).

| Entropy | Rating |
| :--- | :--- |
| `< 40` bits | Weak |
| `40–59` bits | Moderate |
| `60–79` bits | Strong |
| `80+` bits | Very Strong |

### Why `secrets` Instead of `random`?
Python's built-in `random` module uses a predictable pseudo-random generator meant for simulations and games. `spass` uses the `secrets` module (including `secrets.SystemRandom().shuffle()`) instead, which pulls from the OS's cryptographically secure random number generator (CSPRNG) for generating and shuffling passwords.

## Requirements
- Python 3.x (no external packages needed — uses only `string`, `secrets`, `math`, and `re`)
- *(Optional)* `100k-most-used-passwords-NCSC.txt` in the same directory as `spass.py` for common-password blacklisting (the script still runs without it)

## Usage
```bash
git clone https://github.com/Ishaangoutham/spass.git
cd spass
python spass.py
```

## Choose an option when prompted:
```
1 — Generate a 16-character password and view its strength rating
2 — Enter your own password to validate categories, check the common wordlist, and view its entropy rating
```

## Roadmap
- [X] Pattern detection with `re` for repeated characters (`aaaa`), sequences (`1234`), and keyboard walks (`qwerty`)(V3.0)
- [X] Guarantee at least one character from each category in generated passwords(V2.0)
- [X] Common password wordlist checking(V2.0)

## License
  MIT
