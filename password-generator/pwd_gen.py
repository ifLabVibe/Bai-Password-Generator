#!/usr/bin/env python3
"""
密码生成器
功能强大的密码生成和管理工具
"""

import random
import string
import secrets
import json
import os
from datetime import datetime

class PasswordGenerator:
    """密码生成器核心类"""

    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    def generate_password(self, length=12, use_lowercase=True, use_uppercase=True,
                         use_digits=True, use_symbols=True):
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

        # 使用secrets生成安全随机密码
        password = ''.join(secrets.choice(char_pool) for _ in range(length))

        # 确保包含所选类型的字符
        required_chars = []
        if use_lowercase:
            required_chars.append(secrets.choice(self.lowercase))
        if use_uppercase:
            required_chars.append(secrets.choice(self.uppercase))
        if use_digits:
            required_chars.append(secrets.choice(self.digits))
        if use_symbols:
            required_chars.append(secrets.choice(self.symbols))

        password_list = list(password)
        for i, char in enumerate(required_chars):
            if i < len(password_list):
                password_list[i] = char

        random.shuffle(password_list)
        return ''.join(password_list)

    def generate_passphrase(self, num_words=4, separator='-', capitalize=False):
        """生成密码短语"""
        words = [
            'apple', 'banana', 'cherry', 'dragon', 'eagle', 'forest', 'garden', 'house',
            'island', 'jungle', 'kitchen', 'laptop', 'mountain', 'nature', 'ocean', 'planet',
            'quiet', 'river', 'sunset', 'tiger', 'umbrella', 'village', 'window', 'yellow',
            'zebra', 'bridge', 'coffee', 'dream', 'energy', 'flower', 'guitar', 'horizon'
        ]

        selected = [secrets.choice(words) for _ in range(num_words)]
        if capitalize:
            selected = [word.capitalize() for word in selected]

        return separator.join(selected)

    def generate_pin(self, length=4):
        """生成PIN码"""
        return ''.join(secrets.choice(self.digits) for _ in range(length))

    def check_strength(self, password):
        """检查密码强度"""
        score = 0
        issues = []

        # 长度检查
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        else:
            issues.append("密码太短")

        # 字符类型检查
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.symbols for c in password)

        types = sum([has_lower, has_upper, has_digit, has_symbol])
        score += types

        if types < 3:
            issues.append("建议包含更多字符类型")

        # 评分等级
        if score >= 6:
            level = "强"
        elif score >= 4:
            level = "中等"
        else:
            level = "弱"

        return {
            'score': score,
            'level': level,
            'issues': issues,
            'types': types
        }

def main_menu():
    """主菜单"""
    generator = PasswordGenerator()

    print("密码生成器 v1.0")
    print("=" * 40)

    while True:
        print("\n功能菜单:")
        print("1. 生成自定义密码")
        print("2. 生成密码短语")
        print("3. 生成PIN码")
        print("4. 检查密码强度")
        print("5. 批量生成密码")
        print("6. 退出")

        choice = input("\n请选择 (1-6): ").strip()

        if choice == "1":
            # 自定义密码
            try:
                print("\n=== 自定义密码生成 ===")
                length = int(input("长度 (4-50, 默认12): ") or 12)

                print("\n字符类型 (输入y包含):")
                use_lower = input("小写字母? [Y/n]: ").lower() != 'n'
                use_upper = input("大写字母? [Y/n]: ").lower() != 'n'
                use_digits = input("数字? [Y/n]: ").lower() != 'n'
                use_symbols = input("符号? [Y/n]: ").lower() != 'n'

                password = generator.generate_password(
                    length, use_lower, use_upper, use_digits, use_symbols
                )

                strength = generator.check_strength(password)

                print(f"\n生成的密码: {password}")
                print(f"强度: {strength['level']} (评分: {strength['score']}/8)")

                if strength['issues']:
                    print("建议:")
                    for issue in strength['issues']:
                        print(f"  - {issue}")

            except Exception as e:
                print(f"错误: {e}")

        elif choice == "2":
            # 密码短语
            try:
                print("\n=== 密码短语生成 ===")
                words = int(input("单词数 (2-8, 默认4): ") or 4)
                sep = input("分隔符 (默认-): ") or "-"
                cap = input("首字母大写? [y/N]: ").lower() == 'y'

                phrase = generator.generate_passphrase(words, sep, cap)
                strength = generator.check_strength(phrase)

                print(f"\n密码短语: {phrase}")
                print(f"强度: {strength['level']} (评分: {strength['score']}/8)")

            except Exception as e:
                print(f"错误: {e}")

        elif choice == "3":
            # PIN码
            try:
                print("\n=== PIN码生成 ===")
                length = int(input("长度 (4-12, 默认4): ") or 4)
                pin = generator.generate_pin(length)
                print(f"\nPIN码: {pin}")

            except Exception as e:
                print(f"错误: {e}")

        elif choice == "4":
            # 强度检查
            print("\n=== 密码强度检查 ===")
            password = input("请输入密码: ")

            if password:
                strength = generator.check_strength(password)
                print(f"\n密码: {password}")
                print(f"长度: {len(password)}")
                print(f"强度: {strength['level']}")
                print(f"评分: {strength['score']}/8")
                print(f"字符类型: {strength['types']}/4")

                if strength['issues']:
                    print("\n改进建议:")
                    for issue in strength['issues']:
                        print(f"  - {issue}")
                else:
                    print("\n密码强度良好!")

        elif choice == "5":
            # 批量生成
            try:
                print("\n=== 批量生成密码 ===")
                count = int(input("生成数量 (1-10, 默认5): ") or 5)
                length = int(input("密码长度 (8-20, 默认12): ") or 12)

                print(f"\n生成 {count} 个长度为 {length} 的密码:")
                print("-" * 50)

                for i in range(count):
                    pwd = generator.generate_password(length)
                    strength = generator.check_strength(pwd)
                    print(f"{i+1:2d}. {pwd} ({strength['level']})")

            except Exception as e:
                print(f"错误: {e}")

        elif choice == "6":
            print("\n感谢使用密码生成器!")
            break

        else:
            print("无效选择!")

        input("\n按回车继续...")

def demo_passwords():
    """演示不同类型的密码"""
    generator = PasswordGenerator()

    print("\n=== 密码类型演示 ===")

    # 强密码
    strong_pwd = generator.generate_password(16)
    print(f"强密码示例: {strong_pwd}")

    # 密码短语
    phrase = generator.generate_passphrase(4, '-', True)
    print(f"密码短语: {phrase}")

    # PIN码
    pin = generator.generate_pin(6)
    print(f"PIN码: {pin}")

    # 强度对比
    test_passwords = [
        "123456",
        "password",
        "Password123",
        "P@ssw0rd123!",
        strong_pwd
    ]

    print(f"\n强度对比:")
    for pwd in test_passwords:
        strength = generator.check_strength(pwd)
        print(f"{pwd:<15} -> {strength['level']} ({strength['score']}/8)")

if __name__ == "__main__":
    print("密码生成器启动中...")

    # 显示演示
    demo_passwords()

    # 进入主菜单
    main_menu()