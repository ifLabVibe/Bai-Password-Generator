#!/usr/bin/env python3
"""
Interactive Password Generator with GUI
A user-friendly password generation tool with graphical interface
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import string
import secrets
import time
import os
from datetime import datetime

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
            'zebra', 'bridge', 'castle', 'dragon', 'forest', 'garden', 'harbor', 'mystic',
            'amber', 'bronze', 'coral', 'diamond', 'emerald', 'frost', 'galaxy', 'horizon',
            'iris', 'jewel', 'karma', 'lunar', 'marble', 'nova', 'opal', 'pearl'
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
            return "Very Strong", score
        elif score >= 5:
            return "Strong", score
        elif score >= 4:
            return "Good", score
        elif score >= 3:
            return "Fair", score
        else:
            return "Weak", score

class PasswordGeneratorGUI:
    def __init__(self):
        self.generator = PasswordGenerator()

        # Create main window
        self.root = tk.Tk()
        self.root.title("Interactive Password Generator")
        self.root.geometry("800x650")
        self.root.resizable(True, True)

        # Configure style
        self.style = ttk.Style()

        # Variables
        self.current_password = ""
        self.save_directory = ""
        self.save_filename = "generated_passwords.txt"

        self.create_widgets()

    def create_widgets(self):
        # Create save path frame at the top
        self.create_save_path_frame()

        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Password Generator Tab
        self.create_generator_tab(notebook)

        # Passphrase Tab
        self.create_passphrase_tab(notebook)

        # PIN Generator Tab
        self.create_pin_tab(notebook)

        # Strength Checker Tab
        self.create_strength_tab(notebook)

    def create_save_path_frame(self):
        """Create the save path selection frame"""
        save_frame = ttk.LabelFrame(self.root, text="Password Save Settings", padding="10")
        save_frame.pack(fill=tk.X, padx=10, pady=(10, 0))

        # Current save path display
        path_frame = ttk.Frame(save_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(path_frame, text="Save Directory:").pack(side=tk.LEFT)
        self.path_label = ttk.Label(path_frame, text="Not selected", foreground="gray")
        self.path_label.pack(side=tk.LEFT, padx=(10, 0), fill=tk.X, expand=True)

        # Buttons frame
        button_frame = ttk.Frame(save_frame)
        button_frame.pack(fill=tk.X)

        ttk.Button(button_frame, text="Choose Save Directory",
                  command=self.choose_save_directory).pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(button_frame, text="Open Save Directory",
                  command=self.open_save_directory).pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(button_frame, text="View Saved Passwords",
                  command=self.view_saved_passwords).pack(side=tk.LEFT)

    def create_generator_tab(self, notebook):
        # Password Generator Frame
        gen_frame = ttk.Frame(notebook)
        notebook.add(gen_frame, text="Password Generator")

        # Title
        title_label = ttk.Label(gen_frame, text="Custom Password Generator",
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(20, 30))

        # Options Frame
        options_frame = ttk.LabelFrame(gen_frame, text="Password Options", padding="20")
        options_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        # Password Length
        length_frame = ttk.Frame(options_frame)
        length_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(length_frame, text="Password Length:").pack(side=tk.LEFT)
        self.length_var = tk.IntVar(value=12)
        length_scale = ttk.Scale(length_frame, from_=6, to=50, variable=self.length_var,
                                orient=tk.HORIZONTAL, length=300, command=self.update_length_label)
        length_scale.pack(side=tk.LEFT, padx=(20, 10))

        self.length_label = ttk.Label(length_frame, text="12")
        self.length_label.pack(side=tk.LEFT)

        # Character Type Checkboxes
        checkbox_frame = ttk.Frame(options_frame)
        checkbox_frame.pack(fill=tk.X, pady=(0, 10))

        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)

        ttk.Checkbutton(checkbox_frame, text="Lowercase (a-z)",
                       variable=self.use_lowercase).pack(side=tk.LEFT, padx=(0, 20))
        ttk.Checkbutton(checkbox_frame, text="Uppercase (A-Z)",
                       variable=self.use_uppercase).pack(side=tk.LEFT, padx=(0, 20))
        ttk.Checkbutton(checkbox_frame, text="Numbers (0-9)",
                       variable=self.use_digits).pack(side=tk.LEFT, padx=(0, 20))
        ttk.Checkbutton(checkbox_frame, text="Symbols (!@#$...)",
                       variable=self.use_symbols).pack(side=tk.LEFT)

        # Generate Button
        button_frame = ttk.Frame(gen_frame)
        button_frame.pack(pady=20)

        ttk.Button(button_frame, text="Generate Password",
                  command=self.generate_custom_password,
                  style="Accent.TButton").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Generate Multiple",
                  command=self.generate_multiple_passwords).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Copy to Clipboard",
                  command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Save Password",
                  command=self.save_current_password).pack(side=tk.LEFT)

        # Result Frame
        result_frame = ttk.LabelFrame(gen_frame, text="Generated Password(s)", padding="20")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Password display
        self.password_text = tk.Text(result_frame, height=8, font=("Consolas", 11))
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.password_text.yview)
        self.password_text.configure(yscrollcommand=scrollbar.set)

        self.password_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_passphrase_tab(self, notebook):
        # Passphrase Generator Frame
        phrase_frame = ttk.Frame(notebook)
        notebook.add(phrase_frame, text="Passphrase Generator")

        # Title
        title_label = ttk.Label(phrase_frame, text="Passphrase Generator",
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(20, 30))

        # Options Frame
        options_frame = ttk.LabelFrame(phrase_frame, text="Passphrase Options", padding="20")
        options_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        # Number of words
        words_frame = ttk.Frame(options_frame)
        words_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(words_frame, text="Number of Words:").pack(side=tk.LEFT)
        self.words_var = tk.IntVar(value=4)
        words_spinbox = ttk.Spinbox(words_frame, from_=2, to=8, textvariable=self.words_var, width=10)
        words_spinbox.pack(side=tk.LEFT, padx=(20, 0))

        # Separator
        sep_frame = ttk.Frame(options_frame)
        sep_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(sep_frame, text="Separator:").pack(side=tk.LEFT)
        self.separator_var = tk.StringVar(value="-")
        sep_entry = ttk.Entry(sep_frame, textvariable=self.separator_var, width=10)
        sep_entry.pack(side=tk.LEFT, padx=(20, 0))

        # Generate Button
        button_frame = ttk.Frame(phrase_frame)
        button_frame.pack(pady=20)

        ttk.Button(button_frame, text="Generate Passphrase",
                  command=self.generate_phrase,
                  style="Accent.TButton").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Copy to Clipboard",
                  command=self.copy_phrase_to_clipboard).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Save Passphrase",
                  command=self.save_current_passphrase).pack(side=tk.LEFT)

        # Result Frame
        phrase_result_frame = ttk.LabelFrame(phrase_frame, text="Generated Passphrase", padding="20")
        phrase_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.phrase_result = tk.Text(phrase_result_frame, height=6, font=("Consolas", 12))
        phrase_scrollbar = ttk.Scrollbar(phrase_result_frame, orient=tk.VERTICAL, command=self.phrase_result.yview)
        self.phrase_result.configure(yscrollcommand=phrase_scrollbar.set)

        self.phrase_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        phrase_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_pin_tab(self, notebook):
        # PIN Generator Frame
        pin_frame = ttk.Frame(notebook)
        notebook.add(pin_frame, text="PIN Generator")

        # Title
        title_label = ttk.Label(pin_frame, text="PIN Code Generator",
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(20, 30))

        # Options Frame
        options_frame = ttk.LabelFrame(pin_frame, text="PIN Options", padding="20")
        options_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        # PIN Length
        length_frame = ttk.Frame(options_frame)
        length_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(length_frame, text="PIN Length:").pack(side=tk.LEFT)
        self.pin_length_var = tk.IntVar(value=4)
        pin_spinbox = ttk.Spinbox(length_frame, from_=4, to=16, textvariable=self.pin_length_var, width=10)
        pin_spinbox.pack(side=tk.LEFT, padx=(20, 0))

        # Generate Button
        button_frame = ttk.Frame(pin_frame)
        button_frame.pack(pady=20)

        ttk.Button(button_frame, text="Generate PIN",
                  command=self.generate_pin_code,
                  style="Accent.TButton").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Generate Multiple PINs",
                  command=self.generate_multiple_pins).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Copy to Clipboard",
                  command=self.copy_pin_to_clipboard).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Save PIN",
                  command=self.save_current_pin).pack(side=tk.LEFT)

        # Result Frame
        pin_result_frame = ttk.LabelFrame(pin_frame, text="Generated PIN(s)", padding="20")
        pin_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.pin_result = tk.Text(pin_result_frame, height=6, font=("Consolas", 14))
        pin_scrollbar = ttk.Scrollbar(pin_result_frame, orient=tk.VERTICAL, command=self.pin_result.yview)
        self.pin_result.configure(yscrollcommand=pin_scrollbar.set)

        self.pin_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        pin_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_strength_tab(self, notebook):
        # Strength Checker Frame
        strength_frame = ttk.Frame(notebook)
        notebook.add(strength_frame, text="Strength Checker")

        # Title
        title_label = ttk.Label(strength_frame, text="Password Strength Checker",
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(20, 30))

        # Input Frame
        input_frame = ttk.LabelFrame(strength_frame, text="Enter Password to Check", padding="20")
        input_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        self.strength_entry = ttk.Entry(input_frame, width=50, font=("Consolas", 11), show="*")
        self.strength_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.strength_entry.bind('<KeyRelease>', self.check_strength_realtime)

        # Show/Hide password
        self.show_password_var = tk.BooleanVar()
        show_check = ttk.Checkbutton(input_frame, text="Show", variable=self.show_password_var,
                                   command=self.toggle_password_visibility)
        show_check.pack(side=tk.RIGHT, padx=(10, 0))

        # Check Button
        button_frame = ttk.Frame(strength_frame)
        button_frame.pack(pady=10)

        ttk.Button(button_frame, text="Check Strength",
                  command=self.check_password_strength,
                  style="Accent.TButton").pack()

        # Result Frame
        strength_result_frame = ttk.LabelFrame(strength_frame, text="Strength Analysis", padding="20")
        strength_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.strength_result = tk.Text(strength_result_frame, height=10, font=("Arial", 10))
        strength_scrollbar = ttk.Scrollbar(strength_result_frame, orient=tk.VERTICAL, command=self.strength_result.yview)
        self.strength_result.configure(yscrollcommand=strength_scrollbar.set)

        self.strength_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        strength_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def update_length_label(self, value):
        self.length_label.config(text=str(int(float(value))))

    def generate_custom_password(self):
        try:
            length = self.length_var.get()
            use_lower = self.use_lowercase.get()
            use_upper = self.use_uppercase.get()
            use_digits = self.use_digits.get()
            use_symbols = self.use_symbols.get()

            if not any([use_lower, use_upper, use_digits, use_symbols]):
                messagebox.showwarning("Warning", "Please select at least one character type!")
                return

            password = self.generator.generate_password(length, use_lower, use_upper, use_digits, use_symbols)
            strength, score = self.generator.check_strength(password)

            self.password_text.delete(1.0, tk.END)
            self.password_text.insert(tk.END, f"Generated Password:\n{password}\n\n")
            self.password_text.insert(tk.END, f"Length: {len(password)} characters\n")
            self.password_text.insert(tk.END, f"Strength: {strength} (Score: {score}/7)\n\n")

            # Character analysis
            has_lower = any(c.islower() for c in password)
            has_upper = any(c.isupper() for c in password)
            has_digit = any(c.isdigit() for c in password)
            has_symbol = any(c in self.generator.symbols for c in password)

            self.password_text.insert(tk.END, "Character Analysis:\n")
            self.password_text.insert(tk.END, f"  Lowercase: {'Yes' if has_lower else 'No'}\n")
            self.password_text.insert(tk.END, f"  Uppercase: {'Yes' if has_upper else 'No'}\n")
            self.password_text.insert(tk.END, f"  Numbers: {'Yes' if has_digit else 'No'}\n")
            self.password_text.insert(tk.END, f"  Symbols: {'Yes' if has_symbol else 'No'}\n")

            self.current_password = password

        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate password: {str(e)}")

    def generate_multiple_passwords(self):
        try:
            count = 5
            length = self.length_var.get()
            use_lower = self.use_lowercase.get()
            use_upper = self.use_uppercase.get()
            use_digits = self.use_digits.get()
            use_symbols = self.use_symbols.get()

            if not any([use_lower, use_upper, use_digits, use_symbols]):
                messagebox.showwarning("Warning", "Please select at least one character type!")
                return

            self.password_text.delete(1.0, tk.END)
            self.password_text.insert(tk.END, f"Generated {count} passwords:\n")
            self.password_text.insert(tk.END, "=" * 50 + "\n")

            for i in range(count):
                password = self.generator.generate_password(length, use_lower, use_upper, use_digits, use_symbols)
                strength, score = self.generator.check_strength(password)
                self.password_text.insert(tk.END, f"{i+1:2d}. {password:<25} ({strength})\n")

            self.current_password = ""

        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate passwords: {str(e)}")

    def generate_phrase(self):
        try:
            words = self.words_var.get()
            separator = self.separator_var.get()

            passphrase = self.generator.generate_passphrase(words, separator)
            strength, score = self.generator.check_strength(passphrase)

            self.phrase_result.delete(1.0, tk.END)
            self.phrase_result.insert(tk.END, f"Generated Passphrase:\n{passphrase}\n\n")
            self.phrase_result.insert(tk.END, f"Words: {words}\n")
            self.phrase_result.insert(tk.END, f"Length: {len(passphrase)} characters\n")
            self.phrase_result.insert(tk.END, f"Strength: {strength} (Score: {score}/7)\n\n")
            self.phrase_result.insert(tk.END, "Note: Passphrases are easier to remember\nand can be very secure!")

            self.current_passphrase = passphrase

        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate passphrase: {str(e)}")

    def generate_pin_code(self):
        try:
            length = self.pin_length_var.get()
            pin = self.generator.generate_pin(length)

            self.pin_result.delete(1.0, tk.END)
            self.pin_result.insert(tk.END, f"Generated PIN:\n{pin}\n\n")
            self.pin_result.insert(tk.END, f"Length: {length} digits\n")
            self.pin_result.insert(tk.END, "Warning: PINs are less secure than passwords.\nUse only where required.")

            self.current_pin = pin

        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PIN: {str(e)}")

    def generate_multiple_pins(self):
        try:
            count = 5
            length = self.pin_length_var.get()

            self.pin_result.delete(1.0, tk.END)
            self.pin_result.insert(tk.END, f"Generated {count} PINs:\n")
            self.pin_result.insert(tk.END, "=" * 30 + "\n")

            for i in range(count):
                pin = self.generator.generate_pin(length)
                self.pin_result.insert(tk.END, f"{i+1:2d}. {pin}\n")

            self.current_pin = ""

        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PINs: {str(e)}")

    def check_password_strength(self):
        password = self.strength_entry.get()
        if not password:
            messagebox.showwarning("Warning", "Please enter a password to check!")
            return

        strength, score = self.generator.check_strength(password)

        self.strength_result.delete(1.0, tk.END)
        self.strength_result.insert(tk.END, f"Password Analysis\n")
        self.strength_result.insert(tk.END, "=" * 40 + "\n\n")
        self.strength_result.insert(tk.END, f"Password: {'*' * len(password)}\n")
        self.strength_result.insert(tk.END, f"Length: {len(password)} characters\n")
        self.strength_result.insert(tk.END, f"Strength: {strength}\n")
        self.strength_result.insert(tk.END, f"Score: {score}/7\n\n")

        # Character type analysis
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.generator.symbols for c in password)

        self.strength_result.insert(tk.END, "Character Types:\n")
        self.strength_result.insert(tk.END, f"  Lowercase letters: {'Yes' if has_lower else 'No'}\n")
        self.strength_result.insert(tk.END, f"  Uppercase letters: {'Yes' if has_upper else 'No'}\n")
        self.strength_result.insert(tk.END, f"  Numbers: {'Yes' if has_digit else 'No'}\n")
        self.strength_result.insert(tk.END, f"  Symbols: {'Yes' if has_symbol else 'No'}\n\n")

        # Recommendations
        self.strength_result.insert(tk.END, "Recommendations:\n")
        if len(password) < 8:
            self.strength_result.insert(tk.END, "  - Use at least 8 characters\n")
        elif len(password) < 12:
            self.strength_result.insert(tk.END, "  - Consider using 12+ characters\n")

        if not has_lower:
            self.strength_result.insert(tk.END, "  - Add lowercase letters\n")
        if not has_upper:
            self.strength_result.insert(tk.END, "  - Add uppercase letters\n")
        if not has_digit:
            self.strength_result.insert(tk.END, "  - Add numbers\n")
        if not has_symbol:
            self.strength_result.insert(tk.END, "  - Add symbols\n")

        if score >= 6:
            self.strength_result.insert(tk.END, "\nExcellent! This is a strong password.")
        elif score >= 4:
            self.strength_result.insert(tk.END, "\nGood password, but could be stronger.")
        else:
            self.strength_result.insert(tk.END, "\nWeak password. Please improve it.")

    def check_strength_realtime(self, event):
        # Optional: Real-time strength checking as user types
        pass

    def toggle_password_visibility(self):
        if self.show_password_var.get():
            self.strength_entry.config(show="")
        else:
            self.strength_entry.config(show="*")

    def copy_to_clipboard(self):
        if hasattr(self, 'current_password') and self.current_password:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_password)
            messagebox.showinfo("Success", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No password to copy! Generate one first.")

    def copy_phrase_to_clipboard(self):
        if hasattr(self, 'current_passphrase') and self.current_passphrase:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_passphrase)
            messagebox.showinfo("Success", "Passphrase copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No passphrase to copy! Generate one first.")

    def copy_pin_to_clipboard(self):
        if hasattr(self, 'current_pin') and self.current_pin:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_pin)
            messagebox.showinfo("Success", "PIN copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No PIN to copy! Generate one first.")

    def choose_save_directory(self):
        """Let user choose directory to save passwords"""
        directory = filedialog.askdirectory(
            title="Choose Directory to Save Passwords"
        )
        if directory:
            self.save_directory = directory
            # Truncate path if too long for display
            display_path = directory
            if len(display_path) > 60:
                display_path = "..." + display_path[-57:]
            self.path_label.config(text=display_path, foreground="black")
            messagebox.showinfo("Success", f"Save directory set to:\n{directory}")

    def open_save_directory(self):
        """Open the save directory in file explorer"""
        if not self.save_directory:
            messagebox.showwarning("Warning", "Please choose a save directory first!")
            return

        try:
            os.startfile(self.save_directory)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open directory:\n{str(e)}")

    def view_saved_passwords(self):
        """Open the saved passwords file"""
        if not self.save_directory:
            messagebox.showwarning("Warning", "Please choose a save directory first!")
            return

        filepath = os.path.join(self.save_directory, self.save_filename)
        if not os.path.exists(filepath):
            messagebox.showinfo("Info", "No saved passwords file found yet.\nGenerate and save some passwords first!")
            return

        try:
            os.startfile(filepath)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open password file:\n{str(e)}")

    def save_password_to_file(self, password, password_type="Password"):
        """Save a password to the file"""
        if not self.save_directory:
            messagebox.showwarning("Warning", "Please choose a save directory first!")
            return False

        try:
            filepath = os.path.join(self.save_directory, self.save_filename)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Create file if it doesn't exist
            if not os.path.exists(filepath):
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write("Generated Passwords Log\n")
                    f.write("=" * 50 + "\n\n")

            # Append the password
            with open(filepath, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] {password_type}:\n")
                f.write(f"{password}\n")
                f.write("-" * 30 + "\n\n")

            return True

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save password:\n{str(e)}")
            return False

    def save_current_password(self):
        """Save the current generated password"""
        if not hasattr(self, 'current_password') or not self.current_password:
            messagebox.showwarning("Warning", "No password to save! Generate one first.")
            return

        if self.save_password_to_file(self.current_password, "Custom Password"):
            messagebox.showinfo("Success", "Password saved successfully!")

    def save_current_passphrase(self):
        """Save the current generated passphrase"""
        if not hasattr(self, 'current_passphrase') or not self.current_passphrase:
            messagebox.showwarning("Warning", "No passphrase to save! Generate one first.")
            return

        if self.save_password_to_file(self.current_passphrase, "Passphrase"):
            messagebox.showinfo("Success", "Passphrase saved successfully!")

    def save_current_pin(self):
        """Save the current generated PIN"""
        if not hasattr(self, 'current_pin') or not self.current_pin:
            messagebox.showwarning("Warning", "No PIN to save! Generate one first.")
            return

        if self.save_password_to_file(self.current_pin, "PIN Code"):
            messagebox.showinfo("Success", "PIN saved successfully!")

    def run(self):
        self.root.mainloop()

def main():
    app = PasswordGeneratorGUI()
    app.run()

if __name__ == "__main__":
    main()