# spass

A lightweight CLI password strength checker and secure password generator built with Python's standard library.

## Features (v1.0)
* **Secure Password Generator:** Creates 16-character passwords using uppercase letters, lowercase letters, digits, and punctuation.
* **Strength Checker:** Validates passwords against a 10-character minimum and checks for all four character categories.
* **Entropy-Based Scoring:** Estimates brute-force resistance in bits using the *actual* character pool present in the password, rather than assuming the full pool was used.

## How It Works

### Entropy Formula
Password strength is calculated in bits of entropy:

`E = L × log2(R)`

* **L** is the password length.
* **R** is the size of the character pool actually used by the password (`26` for lowercase, `26` for uppercase, `10` for digits, `32` for punctuation — up to `94` total).

| Entropy | Rating |
| :--- | :--- |
| `< 40` bits | Weak |
| `40–59` bits | Moderate |
| `60–79` bits | Strong |
| `80+` bits | Very Strong |

### Why `secrets` Instead of `random`?
Python's built-in `random` module uses a predictable pseudo-random generator meant for simulations and games. `spass` uses the `secrets` module instead, which pulls from the OS's cryptographically secure random number generator (CSPRNG) for generating passwords and security-sensitive values.

## Requirements
* Python 3.x (no external packages needed — uses only `string`, `secrets`, and `math`)

## Usage
```bash
git clone https://github.com/Ishaangoutham/spass.git
cd spass
python spass.py
```

## Choose an option when prompted:
```
1 — Generate a 16-character password and view its strength rating

2 — Enter your own password to check its categories and entropy rating
```
## Roadmap (v2+)
- [ ] Pattern detection with `re` for repeated characters (`aaaa`), sequences (`1234`), and keyboard walks (`qwerty`)
- [ ] Guarantee at least one character from each category in generated passwords
- [ ] Common password wordlist checking

## License
  MIT
