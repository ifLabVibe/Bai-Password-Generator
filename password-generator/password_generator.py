#!/usr/bin/env python3
"""
密码生成器
一个功能强大的密码生成工具，支持多种密码类型和安全级别
"""

import random
import string
import secrets
import hashlib
import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pyperclip

class PasswordGenerator:
    """密码生成器核心类"""

    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.ambiguous_chars = "0O1lI"

    def generate_password(self, length=12, use_lowercase=True, use_uppercase=True,
                         use_digits=True, use_symbols=True, exclude_ambiguous=False):
        """生成密码"""
        if length < 4:
            raise ValueError("密码长度至少为4位")

        char_pool = ""

        if use_lowercase:
            char_pool += self.lowercase
        if use_uppercase:
            char_pool += self.uppercase
        if use_digits:
            char_pool += self.digits
        if use_symbols:
            char_pool += self.symbols

        if not char_pool:
            raise ValueError("至少选择一种字符类型")

        if exclude_ambiguous:
            char_pool = ''.join(c for c in char_pool if c not in self.ambiguous_chars)

        # 使用secrets模块生成更安全的随机密码
        password = ''.join(secrets.choice(char_pool) for _ in range(length))

        # 确保密码包含所选的每种字符类型
        required_chars = []
        if use_lowercase:
            required_chars.append(secrets.choice(self.lowercase))
        if use_uppercase:
            required_chars.append(secrets.choice(self.uppercase))
        if use_digits:
            required_chars.append(secrets.choice(self.digits))
        if use_symbols:
            required_chars.append(secrets.choice(self.symbols))

        # 替换密码中的前几位以确保包含所有类型
        password_list = list(password)
        for i, char in enumerate(required_chars):
            if i < len(password_list):
                password_list[i] = char

        # 打乱顺序
        random.shuffle(password_list)
        return ''.join(password_list)

    def generate_passphrase(self, num_words=4, separator='-', capitalize=False):
        """生成密码短语"""
        # 常用英文单词库
        word_list = [
            'apple', 'banana', 'cherry', 'dragon', 'eagle', 'forest', 'garden', 'house',
            'island', 'jungle', 'kitchen', 'laptop', 'mountain', 'nature', 'ocean', 'planet',
            'quiet', 'river', 'sunset', 'tiger', 'umbrella', 'village', 'window', 'yellow',
            'zebra', 'bridge', 'coffee', 'dream', 'energy', 'flower', 'guitar', 'horizon',
            'magic', 'mystery', 'orange', 'purple', 'rainbow', 'shadow', 'thunder', 'wizard'
        ]

        selected_words = [secrets.choice(word_list) for _ in range(num_words)]

        if capitalize:
            selected_words = [word.capitalize() for word in selected_words]

        return separator.join(selected_words)

    def generate_pin(self, length=4):
        """生成PIN码"""
        return ''.join(secrets.choice(self.digits) for _ in range(length))

    def check_password_strength(self, password):
        """检查密码强度"""
        score = 0
        feedback = []

        # 长度检查
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        else:
            feedback.append("密码太短，建议至少8位")

        # 字符类型检查
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.symbols for c in password)

        char_types = sum([has_lower, has_upper, has_digit, has_symbol])
        score += char_types

        if char_types < 3:
            feedback.append("建议包含更多字符类型（大小写字母、数字、符号）")

        # 重复字符检查
        if len(set(password)) < len(password) * 0.7:
            score -= 1
            feedback.append("包含过多重复字符")

        # 连续字符检查
        consecutive_count = 0
        for i in range(len(password) - 1):
            if ord(password[i+1]) - ord(password[i]) == 1:
                consecutive_count += 1

        if consecutive_count > 2:
            score -= 1
            feedback.append("包含连续字符")

        # 评分转换为强度等级
        if score >= 7:
            strength = "很强"
        elif score >= 5:
            strength = "强"
        elif score >= 3:
            strength = "中等"
        else:
            strength = "弱"

        return {
            'score': score,
            'strength': strength,
            'feedback': feedback,
            'has_lower': has_lower,
            'has_upper': has_upper,
            'has_digit': has_digit,
            'has_symbol': has_symbol
        }

class PasswordManager:
    """密码管理器"""

    def __init__(self, filename='passwords.json'):
        self.filename = filename
        self.passwords = self.load_passwords()

    def load_passwords(self):
        """加载密码"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def save_passwords(self):
        """保存密码"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.passwords, f, ensure_ascii=False, indent=2)

    def add_password(self, service, username, password, notes=''):
        """添加密码"""
        password_id = hashlib.md5(f"{service}{username}".encode()).hexdigest()[:8]

        self.passwords[password_id] = {
            'service': service,
            'username': username,
            'password': password,  # 注意：实际应用中应该加密存储
            'notes': notes,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }

        self.save_passwords()
        return password_id

    def get_passwords(self):
        """获取所有密码"""
        return self.passwords

    def search_passwords(self, query):
        """搜索密码"""
        results = {}
        query_lower = query.lower()

        for pid, data in self.passwords.items():
            if (query_lower in data['service'].lower() or
                query_lower in data['username'].lower() or
                query_lower in data.get('notes', '').lower()):
                results[pid] = data

        return results

class PasswordGeneratorGUI:
    """密码生成器GUI界面"""

    def __init__(self):
        self.generator = PasswordGenerator()
        self.manager = PasswordManager()

        self.root = tk.Tk()
        self.root.title("密码生成器 Pro")
        self.root.geometry("800x600")
        self.root.resizable(True, True)

        self.setup_gui()

    def setup_gui(self):
        """设置GUI界面"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # 创建笔记本控件（选项卡）
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # 密码生成选项卡
        self.create_generator_tab(notebook)

        # 密码管理选项卡
        self.create_manager_tab(notebook)

        # 密码强度检查选项卡
        self.create_strength_tab(notebook)

        main_frame.rowconfigure(0, weight=1)

    def create_generator_tab(self, notebook):
        """创建密码生成选项卡"""
        gen_frame = ttk.Frame(notebook, padding="10")
        notebook.add(gen_frame, text="密码生成")

        # 密码类型选择
        type_frame = ttk.LabelFrame(gen_frame, text="密码类型", padding="10")
        type_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        self.password_type = tk.StringVar(value="custom")
        ttk.Radiobutton(type_frame, text="自定义密码", variable=self.password_type,
                       value="custom", command=self.on_type_change).grid(row=0, column=0, sticky=tk.W)
        ttk.Radiobutton(type_frame, text="密码短语", variable=self.password_type,
                       value="passphrase", command=self.on_type_change).grid(row=0, column=1, sticky=tk.W)
        ttk.Radiobutton(type_frame, text="PIN码", variable=self.password_type,
                       value="pin", command=self.on_type_change).grid(row=0, column=2, sticky=tk.W)

        # 自定义密码选项
        self.custom_frame = ttk.LabelFrame(gen_frame, text="自定义选项", padding="10")
        self.custom_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        # 密码长度
        ttk.Label(self.custom_frame, text="密码长度:").grid(row=0, column=0, sticky=tk.W)
        self.length_var = tk.IntVar(value=12)
        length_scale = ttk.Scale(self.custom_frame, from_=4, to=50, variable=self.length_var,
                               orient=tk.HORIZONTAL, length=200)
        length_scale.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0))
        self.length_label = ttk.Label(self.custom_frame, text="12")
        self.length_label.grid(row=0, column=2, padx=(10, 0))
        length_scale.configure(command=self.update_length_label)

        # 字符类型选择
        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)

        ttk.Checkbutton(self.custom_frame, text="小写字母 (a-z)",
                       variable=self.use_lowercase).grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Checkbutton(self.custom_frame, text="大写字母 (A-Z)",
                       variable=self.use_uppercase).grid(row=1, column=1, sticky=tk.W, pady=5)
        ttk.Checkbutton(self.custom_frame, text="数字 (0-9)",
                       variable=self.use_digits).grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Checkbutton(self.custom_frame, text="符号 (!@#$...)",
                       variable=self.use_symbols).grid(row=2, column=1, sticky=tk.W, pady=5)
        ttk.Checkbutton(self.custom_frame, text="排除易混淆字符 (0O1lI)",
                       variable=self.exclude_ambiguous).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=5)

        # 密码短语选项
        self.phrase_frame = ttk.LabelFrame(gen_frame, text="密码短语选项", padding="10")

        ttk.Label(self.phrase_frame, text="单词数量:").grid(row=0, column=0, sticky=tk.W)
        self.word_count = tk.IntVar(value=4)
        ttk.Spinbox(self.phrase_frame, from_=2, to=8, textvariable=self.word_count,
                   width=10).grid(row=0, column=1, sticky=tk.W, padx=(10, 0))

        ttk.Label(self.phrase_frame, text="分隔符:").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        self.separator = tk.StringVar(value="-")
        ttk.Entry(self.phrase_frame, textvariable=self.separator, width=10).grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(10, 0))

        self.capitalize_words = tk.BooleanVar(value=False)
        ttk.Checkbutton(self.phrase_frame, text="首字母大写",
                       variable=self.capitalize_words).grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))

        # PIN码选项
        self.pin_frame = ttk.LabelFrame(gen_frame, text="PIN码选项", padding="10")

        ttk.Label(self.pin_frame, text="PIN码长度:").grid(row=0, column=0, sticky=tk.W)
        self.pin_length = tk.IntVar(value=4)
        ttk.Spinbox(self.pin_frame, from_=4, to=12, textvariable=self.pin_length,
                   width=10).grid(row=0, column=1, sticky=tk.W, padx=(10, 0))

        # 生成按钮
        button_frame = ttk.Frame(gen_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="生成密码", command=self.generate_password,
                  style="Accent.TButton").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="生成多个", command=self.generate_multiple).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="复制到剪贴板", command=self.copy_to_clipboard).pack(side=tk.LEFT)

        # 结果显示
        result_frame = ttk.LabelFrame(gen_frame, text="生成结果", padding="10")
        result_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))

        self.result_text = tk.Text(result_frame, height=8, width=60, font=("Consolas", 10))
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)

        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        gen_frame.columnconfigure(1, weight=1)
        gen_frame.rowconfigure(5, weight=1)

        # 初始化界面
        self.on_type_change()

    def create_manager_tab(self, notebook):
        """创建密码管理选项卡"""
        mgr_frame = ttk.Frame(notebook, padding="10")
        notebook.add(mgr_frame, text="密码管理")

        # 添加密码部分
        add_frame = ttk.LabelFrame(mgr_frame, text="添加新密码", padding="10")
        add_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        ttk.Label(add_frame, text="服务/网站:").grid(row=0, column=0, sticky=tk.W)
        self.service_entry = ttk.Entry(add_frame, width=30)
        self.service_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0))

        ttk.Label(add_frame, text="用户名:").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        self.username_entry = ttk.Entry(add_frame, width=30)
        self.username_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(10, 0))

        ttk.Label(add_frame, text="密码:").grid(row=2, column=0, sticky=tk.W, pady=(10, 0))
        self.password_entry = ttk.Entry(add_frame, width=30, show="*")
        self.password_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(10, 0))

        ttk.Button(add_frame, text="使用生成的密码", command=self.use_generated_password).grid(row=2, column=2, padx=(10, 0), pady=(10, 0))

        ttk.Label(add_frame, text="备注:").grid(row=3, column=0, sticky=tk.W, pady=(10, 0))
        self.notes_entry = ttk.Entry(add_frame, width=30)
        self.notes_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(10, 0))

        ttk.Button(add_frame, text="保存密码", command=self.save_password).grid(row=4, column=1, pady=(20, 0))

        add_frame.columnconfigure(1, weight=1)

        # 搜索和显示部分
        search_frame = ttk.Frame(mgr_frame)
        search_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        ttk.Label(search_frame, text="搜索:").pack(side=tk.LEFT)
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=(10, 0))
        ttk.Button(search_frame, text="搜索", command=self.search_passwords).pack(side=tk.LEFT, padx=(10, 0))
        ttk.Button(search_frame, text="显示全部", command=self.show_all_passwords).pack(side=tk.LEFT, padx=(10, 0))

        # 密码列表
        list_frame = ttk.LabelFrame(mgr_frame, text="已保存的密码", padding="10")
        list_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # 创建Treeview
        columns = ("service", "username", "notes", "created")
        self.password_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=10)

        # 设置列标题
        self.password_tree.heading("service", text="服务/网站")
        self.password_tree.heading("username", text="用户名")
        self.password_tree.heading("notes", text="备注")
        self.password_tree.heading("created", text="创建时间")

        # 设置列宽
        self.password_tree.column("service", width=150)
        self.password_tree.column("username", width=150)
        self.password_tree.column("notes", width=200)
        self.password_tree.column("created", width=120)

        # 滚动条
        tree_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.password_tree.yview)
        self.password_tree.configure(yscrollcommand=tree_scrollbar.set)

        self.password_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # 双击事件
        self.password_tree.bind("<Double-1>", self.on_password_select)

        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        mgr_frame.columnconfigure(1, weight=1)
        mgr_frame.rowconfigure(2, weight=1)

        # 加载密码
        self.show_all_passwords()

    def create_strength_tab(self, notebook):
        """创建密码强度检查选项卡"""
        strength_frame = ttk.Frame(notebook, padding="10")
        notebook.add(strength_frame, text="强度检查")

        # 输入框
        input_frame = ttk.LabelFrame(strength_frame, text="输入密码", padding="10")
        input_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        ttk.Label(input_frame, text="密码:").grid(row=0, column=0, sticky=tk.W)
        self.strength_entry = ttk.Entry(input_frame, width=40, show="*")
        self.strength_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0))
        self.strength_entry.bind("<KeyRelease>", self.check_strength_realtime)

        show_password = tk.BooleanVar()
        ttk.Checkbutton(input_frame, text="显示密码", variable=show_password,
                       command=lambda: self.toggle_password_visibility(show_password.get())).grid(row=1, column=1, sticky=tk.W, pady=(10, 0))

        input_frame.columnconfigure(1, weight=1)

        # 结果显示
        result_frame = ttk.LabelFrame(strength_frame, text="强度分析", padding="10")
        result_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        self.strength_result = tk.Text(result_frame, height=15, width=60, state=tk.DISABLED)
        strength_scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.strength_result.yview)
        self.strength_result.configure(yscrollcommand=strength_scrollbar.set)

        self.strength_result.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        strength_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        strength_frame.columnconfigure(0, weight=1)
        strength_frame.rowconfigure(1, weight=1)

    def update_length_label(self, value):
        """更新长度标签"""
        self.length_label.config(text=str(int(float(value))))

    def on_type_change(self):
        """密码类型改变时的处理"""
        password_type = self.password_type.get()

        # 隐藏所有选项框架
        self.custom_frame.grid_remove()
        self.phrase_frame.grid_remove()
        self.pin_frame.grid_remove()

        # 显示对应的选项框架
        if password_type == "custom":
            self.custom_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        elif password_type == "passphrase":
            self.phrase_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        elif password_type == "pin":
            self.pin_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

    def generate_password(self):
        """生成密码"""
        try:
            password_type = self.password_type.get()

            if password_type == "custom":
                password = self.generator.generate_password(
                    length=self.length_var.get(),
                    use_lowercase=self.use_lowercase.get(),
                    use_uppercase=self.use_uppercase.get(),
                    use_digits=self.use_digits.get(),
                    use_symbols=self.use_symbols.get(),
                    exclude_ambiguous=self.exclude_ambiguous.get()
                )
            elif password_type == "passphrase":
                password = self.generator.generate_passphrase(
                    num_words=self.word_count.get(),
                    separator=self.separator.get(),
                    capitalize=self.capitalize_words.get()
                )
            elif password_type == "pin":
                password = self.generator.generate_pin(self.pin_length.get())

            # 显示结果
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, f"生成的密码: {password}\n\n")

            # 显示强度分析
            if password_type != "pin":
                strength = self.generator.check_password_strength(password)
                self.result_text.insert(tk.END, f"密码强度: {strength['strength']}\n")
                self.result_text.insert(tk.END, f"安全评分: {strength['score']}/10\n\n")

                if strength['feedback']:
                    self.result_text.insert(tk.END, "建议:\n")
                    for feedback in strength['feedback']:
                        self.result_text.insert(tk.END, f"• {feedback}\n")

            # 保存到变量以便复制
            self.current_password = password

        except Exception as e:
            messagebox.showerror("错误", str(e))

    def generate_multiple(self):
        """生成多个密码"""
        try:
            count = 5  # 生成5个密码
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, f"生成了 {count} 个密码:\n\n")

            for i in range(count):
                password_type = self.password_type.get()

                if password_type == "custom":
                    password = self.generator.generate_password(
                        length=self.length_var.get(),
                        use_lowercase=self.use_lowercase.get(),
                        use_uppercase=self.use_uppercase.get(),
                        use_digits=self.use_digits.get(),
                        use_symbols=self.use_symbols.get(),
                        exclude_ambiguous=self.exclude_ambiguous.get()
                    )
                elif password_type == "passphrase":
                    password = self.generator.generate_passphrase(
                        num_words=self.word_count.get(),
                        separator=self.separator.get(),
                        capitalize=self.capitalize_words.get()
                    )
                elif password_type == "pin":
                    password = self.generator.generate_pin(self.pin_length.get())

                self.result_text.insert(tk.END, f"{i+1}. {password}\n")

            self.current_password = ""  # 清空当前密码

        except Exception as e:
            messagebox.showerror("错误", str(e))

    def copy_to_clipboard(self):
        """复制到剪贴板"""
        if hasattr(self, 'current_password') and self.current_password:
            try:
                pyperclip.copy(self.current_password)
                messagebox.showinfo("成功", "密码已复制到剪贴板")
            except:
                messagebox.showwarning("警告", "无法复制到剪贴板")
        else:
            messagebox.showwarning("警告", "请先生成密码")

    def use_generated_password(self):
        """使用生成的密码"""
        if hasattr(self, 'current_password') and self.current_password:
            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, self.current_password)
        else:
            messagebox.showwarning("警告", "请先生成密码")

    def save_password(self):
        """保存密码"""
        service = self.service_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        notes = self.notes_entry.get().strip()

        if not service or not username or not password:
            messagebox.showwarning("警告", "请填写服务、用户名和密码")
            return

        try:
            password_id = self.manager.add_password(service, username, password, notes)
            messagebox.showinfo("成功", f"密码已保存 (ID: {password_id})")

            # 清空输入框
            self.service_entry.delete(0, tk.END)
            self.username_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            self.notes_entry.delete(0, tk.END)

            # 刷新密码列表
            self.show_all_passwords()

        except Exception as e:
            messagebox.showerror("错误", str(e))

    def search_passwords(self):
        """搜索密码"""
        query = self.search_entry.get().strip()
        if not query:
            self.show_all_passwords()
            return

        results = self.manager.search_passwords(query)
        self.update_password_list(results)

    def show_all_passwords(self):
        """显示所有密码"""
        passwords = self.manager.get_passwords()
        self.update_password_list(passwords)

    def update_password_list(self, passwords):
        """更新密码列表"""
        # 清空当前列表
        for item in self.password_tree.get_children():
            self.password_tree.delete(item)

        # 添加密码条目
        for password_id, data in passwords.items():
            created_date = datetime.fromisoformat(data['created_at']).strftime('%Y-%m-%d')
            self.password_tree.insert("", tk.END, iid=password_id, values=(
                data['service'],
                data['username'],
                data.get('notes', ''),
                created_date
            ))

    def on_password_select(self, event):
        """密码选择事件"""
        selection = self.password_tree.selection()
        if selection:
            password_id = selection[0]
            passwords = self.manager.get_passwords()
            if password_id in passwords:
                data = passwords[password_id]

                # 显示密码详情
                detail = f"服务: {data['service']}\n"
                detail += f"用户名: {data['username']}\n"
                detail += f"密码: {data['password']}\n"
                detail += f"备注: {data.get('notes', '')}\n"
                detail += f"创建时间: {data['created_at']}\n"

                messagebox.showinfo("密码详情", detail)

                # 复制密码到剪贴板
                try:
                    pyperclip.copy(data['password'])
                    messagebox.showinfo("提示", "密码已复制到剪贴板")
                except:
                    pass

    def check_strength_realtime(self, event):
        """实时检查密码强度"""
        password = self.strength_entry.get()
        if password:
            strength = self.generator.check_password_strength(password)

            self.strength_result.config(state=tk.NORMAL)
            self.strength_result.delete(1.0, tk.END)

            # 基本信息
            self.strength_result.insert(tk.END, f"密码长度: {len(password)}\n")
            self.strength_result.insert(tk.END, f"密码强度: {strength['strength']}\n")
            self.strength_result.insert(tk.END, f"安全评分: {strength['score']}/10\n\n")

            # 字符类型分析
            self.strength_result.insert(tk.END, "字符类型分析:\n")
            self.strength_result.insert(tk.END, f"• 小写字母: {'✓' if strength['has_lower'] else '✗'}\n")
            self.strength_result.insert(tk.END, f"• 大写字母: {'✓' if strength['has_upper'] else '✗'}\n")
            self.strength_result.insert(tk.END, f"• 数字: {'✓' if strength['has_digit'] else '✗'}\n")
            self.strength_result.insert(tk.END, f"• 符号: {'✓' if strength['has_symbol'] else '✗'}\n\n")

            # 建议
            if strength['feedback']:
                self.strength_result.insert(tk.END, "改进建议:\n")
                for feedback in strength['feedback']:
                    self.strength_result.insert(tk.END, f"• {feedback}\n")
            else:
                self.strength_result.insert(tk.END, "✓ 密码强度良好，无需改进\n")

            self.strength_result.config(state=tk.DISABLED)
        else:
            self.strength_result.config(state=tk.NORMAL)
            self.strength_result.delete(1.0, tk.END)
            self.strength_result.config(state=tk.DISABLED)

    def toggle_password_visibility(self, show):
        """切换密码可见性"""
        if show:
            self.strength_entry.config(show="")
        else:
            self.strength_entry.config(show="*")

    def run(self):
        """运行GUI"""
        self.root.mainloop()

def main():
    """主函数"""
    try:
        # 检查是否有GUI环境
        app = PasswordGeneratorGUI()
        app.run()
    except:
        # 如果没有GUI环境，使用命令行界面
        print("密码生成器 - 命令行版本")
        print("=" * 40)

        generator = PasswordGenerator()

        while True:
            print("\n选择功能:")
            print("1. 生成自定义密码")
            print("2. 生成密码短语")
            print("3. 生成PIN码")
            print("4. 检查密码强度")
            print("5. 退出")

            choice = input("\n请输入选项 (1-5): ").strip()

            if choice == "1":
                try:
                    length = int(input("密码长度 (4-50): ") or "12")
                    use_lower = input("包含小写字母? (y/n): ").lower().startswith('y')
                    use_upper = input("包含大写字母? (y/n): ").lower().startswith('y')
                    use_digits = input("包含数字? (y/n): ").lower().startswith('y')
                    use_symbols = input("包含符号? (y/n): ").lower().startswith('y')

                    password = generator.generate_password(length, use_lower, use_upper, use_digits, use_symbols)
                    print(f"\n生成的密码: {password}")

                    strength = generator.check_password_strength(password)
                    print(f"密码强度: {strength['strength']}")

                except Exception as e:
                    print(f"错误: {e}")

            elif choice == "2":
                try:
                    words = int(input("单词数量 (2-8): ") or "4")
                    separator = input("分隔符 (默认-): ") or "-"
                    capitalize = input("首字母大写? (y/n): ").lower().startswith('y')

                    password = generator.generate_passphrase(words, separator, capitalize)
                    print(f"\n生成的密码短语: {password}")

                except Exception as e:
                    print(f"错误: {e}")

            elif choice == "3":
                try:
                    length = int(input("PIN码长度 (4-12): ") or "4")
                    pin = generator.generate_pin(length)
                    print(f"\n生成的PIN码: {pin}")

                except Exception as e:
                    print(f"错误: {e}")

            elif choice == "4":
                password = input("请输入要检查的密码: ")
                if password:
                    strength = generator.check_password_strength(password)
                    print(f"\n密码强度: {strength['strength']}")
                    print(f"安全评分: {strength['score']}/10")
                    if strength['feedback']:
                        print("建议:")
                        for feedback in strength['feedback']:
                            print(f"• {feedback}")

            elif choice == "5":
                print("退出程序")
                break

            else:
                print("无效选择")

if __name__ == "__main__":
    main()