#!/usr/bin/env python3
"""
简易密码生成器
无需额外依赖的密码生成工具
"""

import random
import string
import secrets
import json
import os
from datetime import datetime

class PasswordGenerator:
    """密码生成器类"""

    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.ambiguous_chars = "0O1lI"

    def generate_password(self, length=12, use_lowercase=True, use_uppercase=True,
                         use_digits=True, use_symbols=True, exclude_ambiguous=False):
        """生成自定义密码"""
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
        word_list = [
            'apple', 'banana', 'cherry', 'dragon', 'eagle', 'forest', 'garden', 'house',
            'island', 'jungle', 'kitchen', 'laptop', 'mountain', 'nature', 'ocean', 'planet',
            'quiet', 'river', 'sunset', 'tiger', 'umbrella', 'village', 'window', 'yellow',
            'zebra', 'bridge', 'coffee', 'dream', 'energy', 'flower', 'guitar', 'horizon',
            'magic', 'mystery', 'orange', 'purple', 'rainbow', 'shadow', 'thunder', 'wizard',
            'crystal', 'diamond', 'emerald', 'falcon', 'galaxy', 'harbor', 'island', 'jewel',
            'kingdom', 'legend', 'marble', 'nebula', 'orchid', 'phoenix', 'quartz', 'rocket',
            'sapphire', 'tornado', 'unicorn', 'victory', 'warrior', 'xylophone', 'yacht', 'zenith'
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
        if len(password) >= 16:
            score += 3
        elif len(password) >= 12:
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
        unique_chars = len(set(password))
        if unique_chars < len(password) * 0.7:
            score -= 1
            feedback.append("包含过多重复字符")

        # 连续字符检查
        consecutive_count = 0
        for i in range(len(password) - 2):
            if (ord(password[i+1]) - ord(password[i]) == 1 and
                ord(password[i+2]) - ord(password[i+1]) == 1):
                consecutive_count += 1

        if consecutive_count > 0:
            score -= 1
            feedback.append("包含连续字符序列")

        # 常见密码模式检查
        common_patterns = ['123', '456', '789', 'abc', 'qwe', 'asd', 'zxc']
        for pattern in common_patterns:
            if pattern in password.lower():
                score -= 1
                feedback.append("包含常见字符模式")
                break

        # 评分转换为强度等级
        if score >= 8:
            strength = "极强"
            color = "🟢"
        elif score >= 6:
            strength = "很强"
            color = "🔵"
        elif score >= 4:
            strength = "强"
            color = "🟡"
        elif score >= 2:
            strength = "中等"
            color = "🟠"
        else:
            strength = "弱"
            color = "🔴"

        return {
            'score': max(0, score),
            'strength': strength,
            'color': color,
            'feedback': feedback,
            'has_lower': has_lower,
            'has_upper': has_upper,
            'has_digit': has_digit,
            'has_symbol': has_symbol,
            'unique_chars': unique_chars
        }

def generate_multiple_passwords(generator, count=5, **kwargs):
    """生成多个密码"""
    passwords = []
    for i in range(count):
        password = generator.generate_password(**kwargs)
        strength = generator.check_password_strength(password)
        passwords.append({
            'password': password,
            'strength': strength['strength'],
            'score': strength['score']
        })
    return passwords

def interactive_password_generator():
    """交互式密码生成器"""
    generator = PasswordGenerator()

    print("🔐 密码生成器 Pro")
    print("=" * 50)

    while True:
        print("\n📋 功能菜单:")
        print("1. 🔑 生成自定义密码")
        print("2. 📝 生成密码短语")
        print("3. 🔢 生成PIN码")
        print("4. 🔍 检查密码强度")
        print("5. 🎲 生成多个密码")
        print("6. 💡 密码安全建议")
        print("7. 🚪 退出")

        choice = input("\n请输入选项 (1-7): ").strip()

        if choice == "1":
            print("\n🔑 自定义密码生成")
            print("-" * 30)

            try:
                length = int(input("密码长度 (4-128, 默认12): ") or "12")
                if length < 4 or length > 128:
                    print("❌ 长度必须在4-128之间")
                    continue

                print("\n字符类型选择 (输入 y 包含，其他键跳过):")
                use_lower = input("包含小写字母 (a-z)? [Y/n]: ").lower() != 'n'
                use_upper = input("包含大写字母 (A-Z)? [Y/n]: ").lower() != 'n'
                use_digits = input("包含数字 (0-9)? [Y/n]: ").lower() != 'n'
                use_symbols = input("包含符号 (!@#$...)? [Y/n]: ").lower() != 'n'
                exclude_ambiguous = input("排除易混淆字符 (0O1lI)? [y/N]: ").lower() == 'y'

                password = generator.generate_password(
                    length=length,
                    use_lowercase=use_lower,
                    use_uppercase=use_upper,
                    use_digits=use_digits,
                    use_symbols=use_symbols,
                    exclude_ambiguous=exclude_ambiguous
                )

                strength = generator.check_password_strength(password)

                print(f"\n✅ 生成成功!")
                print(f"🔐 密码: {password}")
                print(f"{strength['color']} 强度: {strength['strength']} (评分: {strength['score']}/10)")

                if strength['feedback']:
                    print("\n💡 改进建议:")
                    for feedback in strength['feedback']:
                        print(f"   • {feedback}")

            except ValueError as e:
                print(f"❌ 错误: {e}")
            except Exception as e:
                print(f"❌ 生成失败: {e}")

        elif choice == "2":
            print("\n📝 密码短语生成")
            print("-" * 30)

            try:
                words = int(input("单词数量 (2-10, 默认4): ") or "4")
                if words < 2 or words > 10:
                    print("❌ 单词数量必须在2-10之间")
                    continue

                separator = input("分隔符 (默认'-'): ") or "-"
                capitalize = input("首字母大写? [y/N]: ").lower() == 'y'

                passphrase = generator.generate_passphrase(
                    num_words=words,
                    separator=separator,
                    capitalize=capitalize
                )

                strength = generator.check_password_strength(passphrase)

                print(f"\n✅ 生成成功!")
                print(f"📝 密码短语: {passphrase}")
                print(f"{strength['color']} 强度: {strength['strength']} (评分: {strength['score']}/10)")

            except ValueError as e:
                print(f"❌ 错误: {e}")
            except Exception as e:
                print(f"❌ 生成失败: {e}")

        elif choice == "3":
            print("\n🔢 PIN码生成")
            print("-" * 30)

            try:
                length = int(input("PIN码长度 (4-16, 默认4): ") or "4")
                if length < 4 or length > 16:
                    print("❌ 长度必须在4-16之间")
                    continue

                pin = generator.generate_pin(length)
                print(f"\n✅ 生成成功!")
                print(f"🔢 PIN码: {pin}")

            except ValueError as e:
                print(f"❌ 错误: {e}")
            except Exception as e:
                print(f"❌ 生成失败: {e}")

        elif choice == "4":
            print("\n🔍 密码强度检查")
            print("-" * 30)

            password = input("请输入要检查的密码: ")
            if password:
                strength = generator.check_password_strength(password)

                print(f"\n📊 分析结果:")
                print(f"密码长度: {len(password)} 字符")
                print(f"唯一字符: {strength['unique_chars']} 个")
                print(f"{strength['color']} 强度等级: {strength['strength']}")
                print(f"📈 安全评分: {strength['score']}/10")

                print(f"\n🔤 字符类型分析:")
                print(f"   小写字母: {'✅' if strength['has_lower'] else '❌'}")
                print(f"   大写字母: {'✅' if strength['has_upper'] else '❌'}")
                print(f"   数字: {'✅' if strength['has_digit'] else '❌'}")
                print(f"   符号: {'✅' if strength['has_symbol'] else '❌'}")

                if strength['feedback']:
                    print(f"\n💡 改进建议:")
                    for feedback in strength['feedback']:
                        print(f"   • {feedback}")
                else:
                    print(f"\n🎉 密码强度良好，无需改进!")
            else:
                print("❌ 请输入密码")

        elif choice == "5":
            print("\n🎲 批量密码生成")
            print("-" * 30)

            try:
                count = int(input("生成数量 (1-20, 默认5): ") or "5")
                if count < 1 or count > 20:
                    print("❌ 数量必须在1-20之间")
                    continue

                length = int(input("密码长度 (8-32, 默认12): ") or "12")

                passwords = generate_multiple_passwords(
                    generator,
                    count=count,
                    length=length,
                    use_lowercase=True,
                    use_uppercase=True,
                    use_digits=True,
                    use_symbols=True
                )

                print(f"\n✅ 生成了 {count} 个密码:")
                print("=" * 60)
                for i, pwd_info in enumerate(passwords, 1):
                    print(f"{i:2d}. {pwd_info['password']} ({pwd_info['strength']})")

            except ValueError as e:
                print(f"❌ 错误: {e}")
            except Exception as e:
                print(f"❌ 生成失败: {e}")

        elif choice == "6":
            print("\n💡 密码安全建议")
            print("=" * 50)
            print("🔸 使用至少12位字符的密码")
            print("🔸 包含大小写字母、数字和符号")
            print("🔸 避免使用个人信息（姓名、生日等）")
            print("🔸 不要在多个网站使用相同密码")
            print("🔸 定期更换重要账户密码")
            print("🔸 启用双因素认证(2FA)")
            print("🔸 使用密码管理器")
            print("🔸 不要在公共场所输入密码")
            print("🔸 检查账户是否被泄露：haveibeenpwned.com")
            print("🔸 密码短语比复杂密码更好记忆且同样安全")

        elif choice == "7":
            print("\n👋 感谢使用密码生成器!")
            print("🔐 记住：强密码是网络安全的第一道防线")
            break

        else:
            print("❌ 无效选择，请输入1-7")

def main():
    """主函数"""
    try:
        interactive_password_generator()
    except KeyboardInterrupt:
        print("\n\n👋 程序已退出")
    except Exception as e:
        print(f"\n❌ 程序错误: {e}")

if __name__ == "__main__":
    main()