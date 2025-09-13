#!/usr/bin/env python3
"""
Enhanced Interactive Password Generator with GUI
Features: Multi-language support, Keyboard shortcuts, Password search
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import string
import secrets
import time
import os
import json
import re
from datetime import datetime

class LanguageManager:
    def __init__(self):
        self.current_lang = "zh"  # Default to Chinese
        self.translations = {
            "zh": {
                # Main window
                "title": "增强版密码生成器",
                "save_settings": "密码保存设置",
                "save_directory": "保存目录:",
                "not_selected": "未选择",
                "choose_directory": "选择保存目录",
                "open_directory": "打开保存目录",
                "view_saved": "查看已保存密码",
                "search_passwords": "搜索密码",
                "language": "语言",

                # Tabs
                "password_generator": "密码生成器",
                "passphrase_generator": "密码短语生成器",
                "pin_generator": "PIN码生成器",
                "strength_checker": "强度检查器",
                "password_search": "密码搜索",

                # Password Generator
                "custom_password": "自定义密码生成器",
                "password_options": "密码选项",
                "password_length": "密码长度:",
                "lowercase": "小写字母 (a-z)",
                "uppercase": "大写字母 (A-Z)",
                "numbers": "数字 (0-9)",
                "symbols": "符号 (!@#$...)",
                "generate_password": "生成密码",
                "generate_multiple": "生成多个密码",
                "copy_clipboard": "复制到剪贴板",
                "save_password": "保存密码",
                "generated_passwords": "生成的密码",

                # Passphrase Generator
                "passphrase_options": "密码短语选项",
                "word_count": "单词数量:",
                "separator": "分隔符:",
                "generate_passphrase": "生成密码短语",
                "save_passphrase": "保存密码短语",
                "generated_passphrase": "生成的密码短语",

                # PIN Generator
                "pin_options": "PIN码选项",
                "pin_length": "PIN码长度:",
                "generate_pin": "生成PIN码",
                "generate_multiple_pins": "生成多个PIN码",
                "save_pin": "保存PIN码",
                "generated_pins": "生成的PIN码",

                # Strength Checker
                "strength_checker_title": "密码强度检查器",
                "enter_password": "输入要检查的密码",
                "show": "显示",
                "check_strength": "检查强度",
                "strength_analysis": "强度分析",

                # Search
                "password_search_title": "密码搜索",
                "search_hint": "输入搜索关键词...",
                "search": "搜索",
                "clear_search": "清除搜索",
                "search_results": "搜索结果",
                "no_results": "未找到匹配的密码",

                # Messages
                "success": "成功",
                "warning": "警告",
                "error": "错误",
                "info": "信息",
                "password_copied": "密码已复制到剪贴板!",
                "passphrase_copied": "密码短语已复制到剪贴板!",
                "pin_copied": "PIN码已复制到剪贴板!",
                "password_saved": "密码保存成功!",
                "passphrase_saved": "密码短语保存成功!",
                "pin_saved": "PIN码保存成功!",
                "no_password_copy": "没有密码可复制！请先生成密码。",
                "no_password_save": "没有密码可保存！请先生成密码。",
                "select_char_type": "请至少选择一种字符类型！",
                "choose_directory_first": "请先选择保存目录！",
                "directory_set": "保存目录设置为:",
                "failed_open_dir": "无法打开目录:",
                "no_saved_file": "还没有保存的密码文件。\n请先生成并保存一些密码！",
                "failed_open_file": "无法打开密码文件:",
                "failed_save": "保存密码失败:",
                "enter_password_check": "请输入要检查的密码！",

                # Shortcuts
                "shortcuts_help": "快捷键帮助",
                "shortcut_generate": "Ctrl+G: 生成密码",
                "shortcut_copy": "Ctrl+C: 复制密码",
                "shortcut_save": "Ctrl+S: 保存密码",
                "shortcut_search": "Ctrl+F: 搜索密码",
                "shortcut_help": "F1: 显示快捷键帮助",

                # Menu items
                "menu_language": "语言切换",
                "menu_help": "查看快捷键",
            },

            "en": {
                # Main window
                "title": "Enhanced Password Generator",
                "save_settings": "Password Save Settings",
                "save_directory": "Save Directory:",
                "not_selected": "Not selected",
                "choose_directory": "Choose Save Directory",
                "open_directory": "Open Save Directory",
                "view_saved": "View Saved Passwords",
                "search_passwords": "Search Passwords",
                "language": "Language",

                # Tabs
                "password_generator": "Password Generator",
                "passphrase_generator": "Passphrase Generator",
                "pin_generator": "PIN Generator",
                "strength_checker": "Strength Checker",
                "password_search": "Password Search",

                # Password Generator
                "custom_password": "Custom Password Generator",
                "password_options": "Password Options",
                "password_length": "Password Length:",
                "lowercase": "Lowercase (a-z)",
                "uppercase": "Uppercase (A-Z)",
                "numbers": "Numbers (0-9)",
                "symbols": "Symbols (!@#$...)",
                "generate_password": "Generate Password",
                "generate_multiple": "Generate Multiple",
                "copy_clipboard": "Copy to Clipboard",
                "save_password": "Save Password",
                "generated_passwords": "Generated Password(s)",

                # Passphrase Generator
                "passphrase_options": "Passphrase Options",
                "word_count": "Word Count:",
                "separator": "Separator:",
                "generate_passphrase": "Generate Passphrase",
                "save_passphrase": "Save Passphrase",
                "generated_passphrase": "Generated Passphrase",

                # PIN Generator
                "pin_options": "PIN Options",
                "pin_length": "PIN Length:",
                "generate_pin": "Generate PIN",
                "generate_multiple_pins": "Generate Multiple PINs",
                "save_pin": "Save PIN",
                "generated_pins": "Generated PIN(s)",

                # Strength Checker
                "strength_checker_title": "Password Strength Checker",
                "enter_password": "Enter Password to Check",
                "show": "Show",
                "check_strength": "Check Strength",
                "strength_analysis": "Strength Analysis",

                # Search
                "password_search_title": "Password Search",
                "search_hint": "Enter search keywords...",
                "search": "Search",
                "clear_search": "Clear Search",
                "search_results": "Search Results",
                "no_results": "No matching passwords found",

                # Messages
                "success": "Success",
                "warning": "Warning",
                "error": "Error",
                "info": "Info",
                "password_copied": "Password copied to clipboard!",
                "passphrase_copied": "Passphrase copied to clipboard!",
                "pin_copied": "PIN copied to clipboard!",
                "password_saved": "Password saved successfully!",
                "passphrase_saved": "Passphrase saved successfully!",
                "pin_saved": "PIN saved successfully!",
                "no_password_copy": "No password to copy! Generate one first.",
                "no_password_save": "No password to save! Generate one first.",
                "select_char_type": "Please select at least one character type!",
                "choose_directory_first": "Please choose a save directory first!",
                "directory_set": "Save directory set to:",
                "failed_open_dir": "Failed to open directory:",
                "no_saved_file": "No saved passwords file found yet.\nGenerate and save some passwords first!",
                "failed_open_file": "Failed to open password file:",
                "failed_save": "Failed to save password:",
                "enter_password_check": "Please enter a password to check!",

                # Shortcuts
                "shortcuts_help": "Keyboard Shortcuts Help",
                "shortcut_generate": "Ctrl+G: Generate Password",
                "shortcut_copy": "Ctrl+C: Copy Password",
                "shortcut_save": "Ctrl+S: Save Password",
                "shortcut_search": "Ctrl+F: Search Passwords",
                "shortcut_help": "F1: Show Shortcuts Help",

                # Menu items
                "menu_language": "Language Switch",
                "menu_help": "View Shortcuts",
            }
        }

    def get_text(self, key):
        return self.translations[self.current_lang].get(key, key)

    def set_language(self, lang):
        if lang in self.translations:
            self.current_lang = lang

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

class EnhancedPasswordGeneratorGUI:
    def __init__(self):
        self.generator = PasswordGenerator()
        self.lang_manager = LanguageManager()

        # Create main window
        self.root = tk.Tk()
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        # Variables
        self.current_password = ""
        self.current_passphrase = ""
        self.current_pin = ""
        self.save_directory = ""
        self.save_filename = "generated_passwords.txt"

        self.setup_shortcuts()
        self.create_widgets()
        self.update_language()

    def setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<Control-g>', lambda e: self.shortcut_generate())
        self.root.bind('<Control-c>', lambda e: self.shortcut_copy())
        self.root.bind('<Control-s>', lambda e: self.shortcut_save())
        self.root.bind('<Control-f>', lambda e: self.shortcut_search())
        self.root.bind('<F1>', lambda e: self.show_shortcuts_help())

        # Make sure the window can receive focus for shortcuts
        self.root.focus_set()

    def create_widgets(self):
        # Create top menu bar
        self.create_menu_bar()

        # Create save path frame at the top
        self.create_save_path_frame()

        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Password Generator Tab
        self.create_generator_tab()

        # Passphrase Tab
        self.create_passphrase_tab()

        # PIN Generator Tab
        self.create_pin_tab()

        # Strength Checker Tab
        self.create_strength_tab()

        # Password Search Tab
        self.create_search_tab()

    def create_menu_bar(self):
        """Create the menu bar"""
        self.menubar = tk.Menu(self.root)
        self.root.config(menu=self.menubar)

        # Language menu
        self.lang_menu = tk.Menu(self.menubar, tearoff=0)
        # Will be added to menubar in update_language()

        self.lang_menu.add_radiobutton(label="中文", variable=tk.StringVar(),
                                      value="zh", command=lambda: self.change_language("zh"))
        self.lang_menu.add_radiobutton(label="English", variable=tk.StringVar(),
                                      value="en", command=lambda: self.change_language("en"))

        # Help menu
        self.help_menu = tk.Menu(self.menubar, tearoff=0)
        # Will be added to menubar in update_language()
        self.help_menu.add_command(command=self.show_shortcuts_help)

    def create_save_path_frame(self):
        """Create the save path selection frame"""
        self.save_frame = ttk.LabelFrame(self.root, padding="10")
        self.save_frame.pack(fill=tk.X, padx=10, pady=(10, 0))

        # Current save path display
        path_frame = ttk.Frame(self.save_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))

        self.save_dir_label = ttk.Label(path_frame)
        self.save_dir_label.pack(side=tk.LEFT)
        self.path_label = ttk.Label(path_frame, foreground="gray")
        self.path_label.pack(side=tk.LEFT, padx=(10, 0), fill=tk.X, expand=True)

        # Buttons frame
        button_frame = ttk.Frame(self.save_frame)
        button_frame.pack(fill=tk.X)

        self.choose_dir_btn = ttk.Button(button_frame, command=self.choose_save_directory)
        self.choose_dir_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.open_dir_btn = ttk.Button(button_frame, command=self.open_save_directory)
        self.open_dir_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.view_saved_btn = ttk.Button(button_frame, command=self.view_saved_passwords)
        self.view_saved_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.search_btn = ttk.Button(button_frame, command=self.focus_search_tab)
        self.search_btn.pack(side=tk.LEFT)

    def create_generator_tab(self):
        # Password Generator Frame
        self.gen_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.gen_frame, text="")

        # Title
        self.gen_title_label = ttk.Label(self.gen_frame, font=("Arial", 16, "bold"))
        self.gen_title_label.pack(pady=(20, 30))

        # Options Frame
        self.gen_options_frame = ttk.LabelFrame(self.gen_frame, padding="20")
        self.gen_options_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        # Password Length
        length_frame = ttk.Frame(self.gen_options_frame)
        length_frame.pack(fill=tk.X, pady=(0, 15))

        self.gen_length_label = ttk.Label(length_frame)
        self.gen_length_label.pack(side=tk.LEFT)
        self.length_var = tk.IntVar(value=12)
        length_scale = ttk.Scale(length_frame, from_=6, to=50, variable=self.length_var,
                                orient=tk.HORIZONTAL, length=300, command=self.update_length_label)
        length_scale.pack(side=tk.LEFT, padx=(20, 10))

        self.length_label = ttk.Label(length_frame, text="12")
        self.length_label.pack(side=tk.LEFT)

        # Character Type Checkboxes
        checkbox_frame = ttk.Frame(self.gen_options_frame)
        checkbox_frame.pack(fill=tk.X, pady=(0, 10))

        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)

        self.lowercase_check = ttk.Checkbutton(checkbox_frame, variable=self.use_lowercase)
        self.lowercase_check.pack(side=tk.LEFT, padx=(0, 20))
        self.uppercase_check = ttk.Checkbutton(checkbox_frame, variable=self.use_uppercase)
        self.uppercase_check.pack(side=tk.LEFT, padx=(0, 20))
        self.digits_check = ttk.Checkbutton(checkbox_frame, variable=self.use_digits)
        self.digits_check.pack(side=tk.LEFT, padx=(0, 20))
        self.symbols_check = ttk.Checkbutton(checkbox_frame, variable=self.use_symbols)
        self.symbols_check.pack(side=tk.LEFT)

        # Generate Button
        button_frame = ttk.Frame(self.gen_frame)
        button_frame.pack(pady=20)

        self.gen_password_btn = ttk.Button(button_frame, command=self.generate_custom_password, style="Accent.TButton")
        self.gen_password_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.gen_multiple_btn = ttk.Button(button_frame, command=self.generate_multiple_passwords)
        self.gen_multiple_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.copy_btn = ttk.Button(button_frame, command=self.copy_to_clipboard)
        self.copy_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.save_password_btn = ttk.Button(button_frame, command=self.save_current_password)
        self.save_password_btn.pack(side=tk.LEFT)

        # Result Frame
        self.gen_result_frame = ttk.LabelFrame(self.gen_frame, padding="20")
        self.gen_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Password display
        self.password_text = tk.Text(self.gen_result_frame, height=8, font=("Consolas", 11))
        scrollbar = ttk.Scrollbar(self.gen_result_frame, orient=tk.VERTICAL, command=self.password_text.yview)
        self.password_text.configure(yscrollcommand=scrollbar.set)

        self.password_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_passphrase_tab(self):
        # Passphrase Generator Frame
        self.phrase_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.phrase_frame, text="")

        # Title
        self.phrase_title_label = ttk.Label(self.phrase_frame, font=("Arial", 16, "bold"))
        self.phrase_title_label.pack(pady=(20, 30))

        # Options Frame
        self.phrase_options_frame = ttk.LabelFrame(self.phrase_frame, padding="20")
        self.phrase_options_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        # Number of words
        words_frame = ttk.Frame(self.phrase_options_frame)
        words_frame.pack(fill=tk.X, pady=(0, 15))

        self.phrase_words_label = ttk.Label(words_frame)
        self.phrase_words_label.pack(side=tk.LEFT)
        self.words_var = tk.IntVar(value=4)
        words_spinbox = ttk.Spinbox(words_frame, from_=2, to=8, textvariable=self.words_var, width=10)
        words_spinbox.pack(side=tk.LEFT, padx=(20, 0))

        # Separator
        sep_frame = ttk.Frame(self.phrase_options_frame)
        sep_frame.pack(fill=tk.X, pady=(0, 10))

        self.phrase_sep_label = ttk.Label(sep_frame)
        self.phrase_sep_label.pack(side=tk.LEFT)
        self.separator_var = tk.StringVar(value="-")
        sep_entry = ttk.Entry(sep_frame, textvariable=self.separator_var, width=10)
        sep_entry.pack(side=tk.LEFT, padx=(20, 0))

        # Generate Button
        phrase_button_frame = ttk.Frame(self.phrase_frame)
        phrase_button_frame.pack(pady=20)

        self.gen_phrase_btn = ttk.Button(phrase_button_frame, command=self.generate_phrase, style="Accent.TButton")
        self.gen_phrase_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.copy_phrase_btn = ttk.Button(phrase_button_frame, command=self.copy_phrase_to_clipboard)
        self.copy_phrase_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.save_phrase_btn = ttk.Button(phrase_button_frame, command=self.save_current_passphrase)
        self.save_phrase_btn.pack(side=tk.LEFT)

        # Result Frame
        self.phrase_result_frame = ttk.LabelFrame(self.phrase_frame, padding="20")
        self.phrase_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.phrase_result = tk.Text(self.phrase_result_frame, height=6, font=("Consolas", 12))
        phrase_scrollbar = ttk.Scrollbar(self.phrase_result_frame, orient=tk.VERTICAL, command=self.phrase_result.yview)
        self.phrase_result.configure(yscrollcommand=phrase_scrollbar.set)

        self.phrase_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        phrase_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_pin_tab(self):
        # PIN Generator Frame
        self.pin_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.pin_frame, text="")

        # Title
        self.pin_title_label = ttk.Label(self.pin_frame, font=("Arial", 16, "bold"))
        self.pin_title_label.pack(pady=(20, 30))

        # Options Frame
        self.pin_options_frame = ttk.LabelFrame(self.pin_frame, padding="20")
        self.pin_options_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        # PIN Length
        pin_length_frame = ttk.Frame(self.pin_options_frame)
        pin_length_frame.pack(fill=tk.X, pady=(0, 15))

        self.pin_length_label = ttk.Label(pin_length_frame)
        self.pin_length_label.pack(side=tk.LEFT)
        self.pin_length_var = tk.IntVar(value=4)
        pin_spinbox = ttk.Spinbox(pin_length_frame, from_=4, to=16, textvariable=self.pin_length_var, width=10)
        pin_spinbox.pack(side=tk.LEFT, padx=(20, 0))

        # Generate Button
        pin_button_frame = ttk.Frame(self.pin_frame)
        pin_button_frame.pack(pady=20)

        self.gen_pin_btn = ttk.Button(pin_button_frame, command=self.generate_pin_code, style="Accent.TButton")
        self.gen_pin_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.gen_multiple_pins_btn = ttk.Button(pin_button_frame, command=self.generate_multiple_pins)
        self.gen_multiple_pins_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.copy_pin_btn = ttk.Button(pin_button_frame, command=self.copy_pin_to_clipboard)
        self.copy_pin_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.save_pin_btn = ttk.Button(pin_button_frame, command=self.save_current_pin)
        self.save_pin_btn.pack(side=tk.LEFT)

        # Result Frame
        self.pin_result_frame = ttk.LabelFrame(self.pin_frame, padding="20")
        self.pin_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.pin_result = tk.Text(self.pin_result_frame, height=6, font=("Consolas", 14))
        pin_scrollbar = ttk.Scrollbar(self.pin_result_frame, orient=tk.VERTICAL, command=self.pin_result.yview)
        self.pin_result.configure(yscrollcommand=pin_scrollbar.set)

        self.pin_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        pin_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_strength_tab(self):
        # Strength Checker Frame
        self.strength_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.strength_frame, text="")

        # Title
        self.strength_title_label = ttk.Label(self.strength_frame, font=("Arial", 16, "bold"))
        self.strength_title_label.pack(pady=(20, 30))

        # Input Frame
        self.strength_input_frame = ttk.LabelFrame(self.strength_frame, padding="20")
        self.strength_input_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        self.strength_entry = ttk.Entry(self.strength_input_frame, width=50, font=("Consolas", 11), show="*")
        self.strength_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.strength_entry.bind('<KeyRelease>', self.check_strength_realtime)

        # Show/Hide password
        self.show_password_var = tk.BooleanVar()
        self.show_check = ttk.Checkbutton(self.strength_input_frame, variable=self.show_password_var,
                                   command=self.toggle_password_visibility)
        self.show_check.pack(side=tk.RIGHT, padx=(10, 0))

        # Check Button
        strength_button_frame = ttk.Frame(self.strength_frame)
        strength_button_frame.pack(pady=10)

        self.check_strength_btn = ttk.Button(strength_button_frame, command=self.check_password_strength, style="Accent.TButton")
        self.check_strength_btn.pack()

        # Result Frame
        self.strength_result_frame = ttk.LabelFrame(self.strength_frame, padding="20")
        self.strength_result_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.strength_result = tk.Text(self.strength_result_frame, height=10, font=("Arial", 10))
        strength_scrollbar = ttk.Scrollbar(self.strength_result_frame, orient=tk.VERTICAL, command=self.strength_result.yview)
        self.strength_result.configure(yscrollcommand=strength_scrollbar.set)

        self.strength_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        strength_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_search_tab(self):
        """Create the password search tab"""
        self.search_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.search_frame, text="")

        # Title
        self.search_title_label = ttk.Label(self.search_frame, font=("Arial", 16, "bold"))
        self.search_title_label.pack(pady=(20, 30))

        # Search Input Frame
        self.search_input_frame = ttk.LabelFrame(self.search_frame, padding="20")
        self.search_input_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        self.search_entry = ttk.Entry(self.search_input_frame, width=50, font=("Arial", 11))
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.search_entry.bind('<Return>', lambda e: self.search_passwords())

        self.search_passwords_btn = ttk.Button(self.search_input_frame, command=self.search_passwords, style="Accent.TButton")
        self.search_passwords_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.clear_search_btn = ttk.Button(self.search_input_frame, command=self.clear_search)
        self.clear_search_btn.pack(side=tk.LEFT)

        # Search Results Frame
        self.search_results_frame = ttk.LabelFrame(self.search_frame, padding="20")
        self.search_results_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        self.search_results = tk.Text(self.search_results_frame, height=12, font=("Consolas", 10))
        search_scrollbar = ttk.Scrollbar(self.search_results_frame, orient=tk.VERTICAL, command=self.search_results.yview)
        self.search_results.configure(yscrollcommand=search_scrollbar.set)

        self.search_results.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        search_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Make search results read-only but allow text selection
        self.search_results.bind("<Button-1>", lambda event: self.search_results.focus_set())

    def change_language(self, lang):
        """Change interface language"""
        self.lang_manager.set_language(lang)
        self.update_language()

    def update_language(self):
        """Update all text elements with current language"""
        # Window title
        self.root.title(self.lang_manager.get_text("title"))

        # Clear and rebuild menu bar
        self.menubar.delete(0, tk.END)

        # Add menus with localized labels
        self.menubar.add_cascade(label=self.lang_manager.get_text("menu_language"), menu=self.lang_menu)
        self.menubar.add_cascade(label=self.lang_manager.get_text("menu_help"), menu=self.help_menu)

        # Save frame
        self.save_frame.config(text=self.lang_manager.get_text("save_settings"))
        self.save_dir_label.config(text=self.lang_manager.get_text("save_directory"))
        if not self.save_directory:
            self.path_label.config(text=self.lang_manager.get_text("not_selected"))
        self.choose_dir_btn.config(text=self.lang_manager.get_text("choose_directory"))
        self.open_dir_btn.config(text=self.lang_manager.get_text("open_directory"))
        self.view_saved_btn.config(text=self.lang_manager.get_text("view_saved"))
        self.search_btn.config(text=self.lang_manager.get_text("search_passwords"))

        # Tab titles
        self.notebook.tab(0, text=self.lang_manager.get_text("password_generator"))
        self.notebook.tab(1, text=self.lang_manager.get_text("passphrase_generator"))
        self.notebook.tab(2, text=self.lang_manager.get_text("pin_generator"))
        self.notebook.tab(3, text=self.lang_manager.get_text("strength_checker"))
        self.notebook.tab(4, text=self.lang_manager.get_text("password_search"))

        # Password Generator Tab
        self.gen_title_label.config(text=self.lang_manager.get_text("custom_password"))
        self.gen_options_frame.config(text=self.lang_manager.get_text("password_options"))
        self.gen_length_label.config(text=self.lang_manager.get_text("password_length"))
        self.lowercase_check.config(text=self.lang_manager.get_text("lowercase"))
        self.uppercase_check.config(text=self.lang_manager.get_text("uppercase"))
        self.digits_check.config(text=self.lang_manager.get_text("numbers"))
        self.symbols_check.config(text=self.lang_manager.get_text("symbols"))
        self.gen_password_btn.config(text=self.lang_manager.get_text("generate_password"))
        self.gen_multiple_btn.config(text=self.lang_manager.get_text("generate_multiple"))
        self.copy_btn.config(text=self.lang_manager.get_text("copy_clipboard"))
        self.save_password_btn.config(text=self.lang_manager.get_text("save_password"))
        self.gen_result_frame.config(text=self.lang_manager.get_text("generated_passwords"))

        # Passphrase Tab
        self.phrase_title_label.config(text=self.lang_manager.get_text("passphrase_generator"))
        self.phrase_options_frame.config(text=self.lang_manager.get_text("passphrase_options"))
        self.phrase_words_label.config(text=self.lang_manager.get_text("word_count"))
        self.phrase_sep_label.config(text=self.lang_manager.get_text("separator"))
        self.gen_phrase_btn.config(text=self.lang_manager.get_text("generate_passphrase"))
        self.copy_phrase_btn.config(text=self.lang_manager.get_text("copy_clipboard"))
        self.save_phrase_btn.config(text=self.lang_manager.get_text("save_passphrase"))
        self.phrase_result_frame.config(text=self.lang_manager.get_text("generated_passphrase"))

        # PIN Tab
        self.pin_title_label.config(text=self.lang_manager.get_text("pin_generator"))
        self.pin_options_frame.config(text=self.lang_manager.get_text("pin_options"))
        self.pin_length_label.config(text=self.lang_manager.get_text("pin_length"))
        self.gen_pin_btn.config(text=self.lang_manager.get_text("generate_pin"))
        self.gen_multiple_pins_btn.config(text=self.lang_manager.get_text("generate_multiple_pins"))
        self.copy_pin_btn.config(text=self.lang_manager.get_text("copy_clipboard"))
        self.save_pin_btn.config(text=self.lang_manager.get_text("save_pin"))
        self.pin_result_frame.config(text=self.lang_manager.get_text("generated_pins"))

        # Strength Checker Tab
        self.strength_title_label.config(text=self.lang_manager.get_text("strength_checker_title"))
        self.strength_input_frame.config(text=self.lang_manager.get_text("enter_password"))
        self.show_check.config(text=self.lang_manager.get_text("show"))
        self.check_strength_btn.config(text=self.lang_manager.get_text("check_strength"))
        self.strength_result_frame.config(text=self.lang_manager.get_text("strength_analysis"))

        # Search Tab
        self.search_title_label.config(text=self.lang_manager.get_text("password_search_title"))
        self.search_input_frame.config(text=self.lang_manager.get_text("password_search"))
        self.search_entry.delete(0, tk.END)
        self.search_entry.insert(0, self.lang_manager.get_text("search_hint"))
        self.search_entry.bind('<FocusIn>', self.clear_search_hint)
        self.search_passwords_btn.config(text=self.lang_manager.get_text("search"))
        self.clear_search_btn.config(text=self.lang_manager.get_text("clear_search"))
        self.search_results_frame.config(text=self.lang_manager.get_text("search_results"))

    def clear_search_hint(self, event):
        """Clear search hint when entry gets focus"""
        if self.search_entry.get() == self.lang_manager.get_text("search_hint"):
            self.search_entry.delete(0, tk.END)

    # Shortcut methods
    def shortcut_generate(self):
        """Generate password via shortcut"""
        current_tab = self.notebook.index(self.notebook.select())
        if current_tab == 0:  # Password Generator
            self.generate_custom_password()
        elif current_tab == 1:  # Passphrase
            self.generate_phrase()
        elif current_tab == 2:  # PIN
            self.generate_pin_code()

    def shortcut_copy(self):
        """Copy current password via shortcut"""
        current_tab = self.notebook.index(self.notebook.select())
        if current_tab == 0:  # Password Generator
            self.copy_to_clipboard()
        elif current_tab == 1:  # Passphrase
            self.copy_phrase_to_clipboard()
        elif current_tab == 2:  # PIN
            self.copy_pin_to_clipboard()

    def shortcut_save(self):
        """Save current password via shortcut"""
        current_tab = self.notebook.index(self.notebook.select())
        if current_tab == 0:  # Password Generator
            self.save_current_password()
        elif current_tab == 1:  # Passphrase
            self.save_current_passphrase()
        elif current_tab == 2:  # PIN
            self.save_current_pin()

    def shortcut_search(self):
        """Focus search tab via shortcut"""
        self.focus_search_tab()

    def focus_search_tab(self):
        """Switch to search tab and focus search entry"""
        self.notebook.select(4)  # Search tab index
        self.search_entry.focus_set()
        if self.search_entry.get() == self.lang_manager.get_text("search_hint"):
            self.search_entry.delete(0, tk.END)

    def show_shortcuts_help(self):
        """Show keyboard shortcuts help"""
        help_text = f"""
{self.lang_manager.get_text("shortcuts_help")}

{self.lang_manager.get_text("shortcut_generate")}
{self.lang_manager.get_text("shortcut_copy")}
{self.lang_manager.get_text("shortcut_save")}
{self.lang_manager.get_text("shortcut_search")}
{self.lang_manager.get_text("shortcut_help")}
        """
        messagebox.showinfo(self.lang_manager.get_text("shortcuts_help"), help_text.strip())

    # Search functionality
    def search_passwords(self):
        """Search through saved passwords"""
        if not self.save_directory:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("choose_directory_first")
            )
            return

        filepath = os.path.join(self.save_directory, self.save_filename)
        if not os.path.exists(filepath):
            messagebox.showinfo(
                self.lang_manager.get_text("info"),
                self.lang_manager.get_text("no_saved_file")
            )
            return

        search_term = self.search_entry.get().strip()
        if search_term == self.lang_manager.get_text("search_hint") or not search_term:
            # Show all passwords if no search term
            search_term = ""

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # Parse the file content
            results = self.parse_saved_passwords(content, search_term)
            self.display_search_results(results, search_term)

        except Exception as e:
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"{self.lang_manager.get_text('failed_open_file')}\n{str(e)}"
            )

    def parse_saved_passwords(self, content, search_term):
        """Parse saved passwords file and search for matches"""
        results = []

        # Split content by entries
        entries = re.split(r'-{20,}', content)

        for entry in entries:
            entry = entry.strip()
            if not entry or entry.startswith('Generated Passwords Log'):
                continue

            # Extract timestamp, type, and password
            lines = entry.split('\n')
            if len(lines) >= 2:
                # First line should contain timestamp and type
                header_line = lines[0].strip()
                if header_line.startswith('['):
                    # Extract timestamp and type
                    timestamp_match = re.match(r'\[(.*?)\]\s*(.*?):', header_line)
                    if timestamp_match:
                        timestamp_str = timestamp_match.group(1)
                        password_type = timestamp_match.group(2)

                        # Second line should be the password
                        password = lines[1].strip() if len(lines) > 1 else ""

                        # Convert timestamp for sorting (newest first)
                        try:
                            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
                        except:
                            timestamp = datetime.min

                        # Search filter
                        if not search_term or (
                            search_term.lower() in password.lower() or
                            search_term.lower() in password_type.lower() or
                            search_term.lower() in timestamp_str.lower()
                        ):
                            results.append({
                                'timestamp': timestamp,
                                'timestamp_str': timestamp_str,
                                'type': password_type,
                                'password': password
                            })

        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x['timestamp'], reverse=True)
        return results

    def display_search_results(self, results, search_term):
        """Display search results in the text widget"""
        self.search_results.delete(1.0, tk.END)

        if not results:
            self.search_results.insert(tk.END, self.lang_manager.get_text("no_results"))
            return

        if search_term:
            self.search_results.insert(tk.END, f"Search results for: '{search_term}'\n")
            self.search_results.insert(tk.END, "=" * 50 + "\n\n")
        else:
            self.search_results.insert(tk.END, "All saved passwords (newest first):\n")
            self.search_results.insert(tk.END, "=" * 50 + "\n\n")

        for i, result in enumerate(results, 1):
            self.search_results.insert(tk.END, f"{i:2d}. [{result['timestamp_str']}] {result['type']}\n")
            self.search_results.insert(tk.END, f"    {result['password']}\n")
            self.search_results.insert(tk.END, "-" * 40 + "\n")

    def clear_search(self):
        """Clear search and show all passwords"""
        self.search_entry.delete(0, tk.END)
        self.search_entry.insert(0, self.lang_manager.get_text("search_hint"))
        self.search_results.delete(1.0, tk.END)

    # Original methods (with language support added to messages)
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
                messagebox.showwarning(
                    self.lang_manager.get_text("warning"),
                    self.lang_manager.get_text("select_char_type")
                )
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
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"Failed to generate password: {str(e)}"
            )

    def generate_multiple_passwords(self):
        try:
            count = 5
            length = self.length_var.get()
            use_lower = self.use_lowercase.get()
            use_upper = self.use_uppercase.get()
            use_digits = self.use_digits.get()
            use_symbols = self.use_symbols.get()

            if not any([use_lower, use_upper, use_digits, use_symbols]):
                messagebox.showwarning(
                    self.lang_manager.get_text("warning"),
                    self.lang_manager.get_text("select_char_type")
                )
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
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"Failed to generate passwords: {str(e)}"
            )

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
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"Failed to generate passphrase: {str(e)}"
            )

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
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"Failed to generate PIN: {str(e)}"
            )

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
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"Failed to generate PINs: {str(e)}"
            )

    def check_password_strength(self):
        password = self.strength_entry.get()
        if not password:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("enter_password_check")
            )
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
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                self.lang_manager.get_text("password_copied")
            )
        else:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("no_password_copy")
            )

    def copy_phrase_to_clipboard(self):
        if hasattr(self, 'current_passphrase') and self.current_passphrase:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_passphrase)
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                self.lang_manager.get_text("passphrase_copied")
            )
        else:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("no_password_copy")
            )

    def copy_pin_to_clipboard(self):
        if hasattr(self, 'current_pin') and self.current_pin:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_pin)
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                self.lang_manager.get_text("pin_copied")
            )
        else:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("no_password_copy")
            )

    def choose_save_directory(self):
        directory = filedialog.askdirectory(
            title=self.lang_manager.get_text("choose_directory")
        )
        if directory:
            self.save_directory = directory
            # Truncate path if too long for display
            display_path = directory
            if len(display_path) > 60:
                display_path = "..." + display_path[-57:]
            self.path_label.config(text=display_path, foreground="black")
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                f"{self.lang_manager.get_text('directory_set')}\n{directory}"
            )

    def open_save_directory(self):
        if not self.save_directory:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("choose_directory_first")
            )
            return

        try:
            os.startfile(self.save_directory)
        except Exception as e:
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"{self.lang_manager.get_text('failed_open_dir')}\n{str(e)}"
            )

    def view_saved_passwords(self):
        if not self.save_directory:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("choose_directory_first")
            )
            return

        filepath = os.path.join(self.save_directory, self.save_filename)
        if not os.path.exists(filepath):
            messagebox.showinfo(
                self.lang_manager.get_text("info"),
                self.lang_manager.get_text("no_saved_file")
            )
            return

        try:
            os.startfile(filepath)
        except Exception as e:
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"{self.lang_manager.get_text('failed_open_file')}\n{str(e)}"
            )

    def save_password_to_file(self, password, password_type="Password"):
        if not self.save_directory:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("choose_directory_first")
            )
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
            messagebox.showerror(
                self.lang_manager.get_text("error"),
                f"{self.lang_manager.get_text('failed_save')}\n{str(e)}"
            )
            return False

    def save_current_password(self):
        if not hasattr(self, 'current_password') or not self.current_password:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("no_password_save")
            )
            return

        if self.save_password_to_file(self.current_password, "Custom Password"):
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                self.lang_manager.get_text("password_saved")
            )

    def save_current_passphrase(self):
        if not hasattr(self, 'current_passphrase') or not self.current_passphrase:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("no_password_save")
            )
            return

        if self.save_password_to_file(self.current_passphrase, "Passphrase"):
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                self.lang_manager.get_text("passphrase_saved")
            )

    def save_current_pin(self):
        if not hasattr(self, 'current_pin') or not self.current_pin:
            messagebox.showwarning(
                self.lang_manager.get_text("warning"),
                self.lang_manager.get_text("no_password_save")
            )
            return

        if self.save_password_to_file(self.current_pin, "PIN Code"):
            messagebox.showinfo(
                self.lang_manager.get_text("success"),
                self.lang_manager.get_text("pin_saved")
            )

    def run(self):
        self.root.mainloop()

def main():
    app = EnhancedPasswordGeneratorGUI()
    app.run()

if __name__ == "__main__":
    main()