#!/usr/bin/env python3
"""
Clean Password Generator
A simple and effective password generation tool
"""

import random
import string
import secrets
import time

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    def generate_password(self, length=12, use_lower=True, use_upper=True,
                         use_digits=True, use_symbols=True):
        char_pool = ""
        if use_lower:
            char_pool += self.lowercase
        if use_upper:
            char_pool += self.uppercase
        if use_digits:
            char_pool += self.digits
        if use_symbols:
            char_pool += self.symbols

        if not char_pool:
            return "Error: No character types selected"

        password = ''.join(secrets.choice(char_pool) for _ in range(length))

        # Ensure all selected types are included
        required = []
        if use_lower:
            required.append(secrets.choice(self.lowercase))
        if use_upper:
            required.append(secrets.choice(self.uppercase))
        if use_digits:
            required.append(secrets.choice(self.digits))
        if use_symbols:
            required.append(secrets.choice(self.symbols))

        pwd_list = list(password)
        for i, char in enumerate(required):
            if i < len(pwd_list):
                pwd_list[i] = char

        random.shuffle(pwd_list)
        return ''.join(pwd_list)

    def generate_passphrase(self, words=4, separator='-'):
        word_list = [
            'apple', 'brave', 'cloud', 'dream', 'eagle', 'flame', 'green', 'happy',
            'island', 'jungle', 'knight', 'light', 'magic', 'night', 'ocean', 'peace',
            'quick', 'river', 'storm', 'truth', 'unity', 'voice', 'water', 'youth',
            'zebra', 'bridge', 'castle', 'dragon', 'forest', 'garden', 'harbor', 'mystic'
        ]

        selected = [secrets.choice(word_list) for _ in range(words)]
        return separator.join(selected)

    def generate_pin(self, length=4):
        return ''.join(secrets.choice(self.digits) for _ in range(length))

    def check_strength(self, password):
        score = 0

        if len(password) >= 16:
            score += 3
        elif len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1

        if any(c.islower() for c in password):
            score += 1
        if any(c.isupper() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in self.symbols for c in password):
            score += 1

        if score >= 6:
            return "Very Strong"
        elif score >= 5:
            return "Strong"
        elif score >= 4:
            return "Good"
        elif score >= 3:
            return "Fair"
        else:
            return "Weak"

def main():
    gen = PasswordGenerator()

    print("Password Generator Demo")
    print("=" * 50)

    # 1. Different password types
    print("\n1. Password Types:")
    print("-" * 30)

    configs = [
        {"length": 8, "desc": "Basic (8 chars)"},
        {"length": 12, "desc": "Standard (12 chars)"},
        {"length": 16, "desc": "Strong (16 chars)"},
        {"length": 12, "use_symbols": False, "desc": "No symbols"},
    ]

    for config in configs:
        desc = config.pop("desc")
        pwd = gen.generate_password(**config)
        strength = gen.check_strength(pwd)
        print(f"{desc:<18}: {pwd:<20} ({strength})")

    # 2. Passphrases
    print(f"\n2. Passphrases:")
    print("-" * 30)

    for words in [3, 4, 5]:
        phrase = gen.generate_passphrase(words)
        strength = gen.check_strength(phrase)
        print(f"{words} words          : {phrase:<25} ({strength})")

    # 3. PIN codes
    print(f"\n3. PIN Codes:")
    print("-" * 30)

    for length in [4, 6, 8]:
        pin = gen.generate_pin(length)
        print(f"{length} digits         : {pin}")

    # 4. Strength comparison
    print(f"\n4. Strength Test:")
    print("-" * 30)

    test_passwords = [
        "123456",
        "password",
        "Password1",
        "P@ssw0rd123",
        gen.generate_password(16)
    ]

    for pwd in test_passwords:
        strength = gen.check_strength(pwd)
        print(f"{pwd:<20} -> {strength}")

    # 5. Batch generation
    print(f"\n5. Batch Generation (5 passwords):")
    print("-" * 30)

    for i in range(5):
        pwd = gen.generate_password(12)
        strength = gen.check_strength(pwd)
        print(f"{i+1}. {pwd} ({strength})")

    # 6. Performance test
    print(f"\n6. Performance Test:")
    print("-" * 30)

    start_time = time.time()
    passwords = [gen.generate_password(12) for _ in range(1000)]
    end_time = time.time()

    duration = end_time - start_time
    unique_count = len(set(passwords))

    print(f"Generated 1000 passwords in {duration:.3f} seconds")
    print(f"Speed: {1000/duration:.0f} passwords/second")
    print(f"Uniqueness: {unique_count}/1000 ({unique_count/10:.1f}%)")

    # 7. Different scenarios
    print(f"\n7. Password Scenarios:")
    print("-" * 30)

    scenarios = [
        {"name": "Banking", "length": 16, "use_symbols": True},
        {"name": "Email", "length": 14, "use_symbols": True},
        {"name": "Social Media", "length": 12, "use_symbols": False},
        {"name": "WiFi", "length": 15, "use_symbols": False}
    ]

    for scenario in scenarios:
        name = scenario.pop("name")
        pwd = gen.generate_password(**scenario)
        strength = gen.check_strength(pwd)
        print(f"{name:<12}: {pwd:<18} ({strength})")

    # 8. Security tips
    print(f"\n8. Security Tips:")
    print("-" * 30)
    print("- Use at least 12 characters")
    print("- Include uppercase, lowercase, numbers, symbols")
    print("- Avoid personal information")
    print("- Use unique passwords for different accounts")
    print("- Change passwords regularly")
    print("- Enable two-factor authentication")
    print("- Consider using a password manager")

    print(f"\n" + "=" * 50)
    print("Demo completed successfully!")
    print("Strong passwords are your first line of defense.")
    print("=" * 50)

if __name__ == "__main__":
    main()