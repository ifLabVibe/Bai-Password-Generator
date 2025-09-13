#!/usr/bin/env python3
"""
密码生成器演示版
展示各种密码生成功能
"""

import random
import string
import secrets
import time

class PasswordGenerator:
    """密码生成器"""

    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    def generate_password(self, length=12, use_lower=True, use_upper=True,
                         use_digits=True, use_symbols=True):
        """生成自定义密码"""
        char_pool = ""
        if use_lower:
            char_pool += self.lowercase
        if use_upper:
            char_pool += self.uppercase
        if use_digits:
            char_pool += self.digits
        if use_symbols:
            char_pool += self.symbols

        password = ''.join(secrets.choice(char_pool) for _ in range(length))

        # 确保包含各类字符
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
        """生成密码短语"""
        word_list = [
            'apple', 'brave', 'cloud', 'dream', 'eagle', 'flame', 'green', 'happy',
            'island', 'jungle', 'knight', 'light', 'magic', 'night', 'ocean', 'peace',
            'quick', 'river', 'storm', 'truth', 'unity', 'voice', 'water', 'youth',
            'zebra', 'bridge', 'castle', 'dragon', 'forest', 'garden', 'harbor', 'mystic'
        ]

        selected = [secrets.choice(word_list) for _ in range(words)]
        return separator.join(selected)

    def generate_pin(self, length=4):
        """生成PIN码"""
        return ''.join(secrets.choice(self.digits) for _ in range(length))

    def check_strength(self, password):
        """检查密码强度"""
        score = 0

        # 长度评分
        if len(password) >= 16:
            score += 3
        elif len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1

        # 字符类型评分
        if any(c.islower() for c in password):
            score += 1
        if any(c.isupper() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in self.symbols for c in password):
            score += 1

        # 评级
        if score >= 6:
            return "极强"
        elif score >= 5:
            return "很强"
        elif score >= 4:
            return "强"
        elif score >= 3:
            return "中等"
        else:
            return "弱"

def demo_all_features():
    """演示所有功能"""
    gen = PasswordGenerator()

    print("密码生成器功能演示")
    print("=" * 50)

    print("\n1. 强密码生成演示:")
    print("-" * 30)

    configs = [
        {"length": 8, "desc": "基础密码(8位)"},
        {"length": 12, "desc": "推荐密码(12位)"},
        {"length": 16, "desc": "强密码(16位)"},
        {"length": 12, "use_symbols": False, "desc": "无符号密码"},
        {"length": 10, "use_lower": False, "desc": "无小写密码"}
    ]

    for config in configs:
        desc = config.pop("desc")
        pwd = gen.generate_password(**config)
        strength = gen.check_strength(pwd)
        print(f"{desc:<15}: {pwd:<20} ({strength})")

    print(f"\n2. 密码短语演示:")
    print("-" * 30)

    phrase_configs = [
        {"words": 3, "separator": "-", "desc": "3词短语"},
        {"words": 4, "separator": ".", "desc": "4词短语"},
        {"words": 5, "separator": "_", "desc": "5词短语"},
        {"words": 4, "separator": "", "desc": "无分隔符"}
    ]

    for config in phrase_configs:
        desc = config.pop("desc")
        phrase = gen.generate_passphrase(**config)
        strength = gen.check_strength(phrase)
        print(f"{desc:<15}: {phrase:<25} ({strength})")

    print(f"\n3. PIN码演示:")
    print("-" * 30)

    for length in [4, 6, 8]:
        pin = gen.generate_pin(length)
        print(f"{length}位PIN码     : {pin}")

    print(f"\n4. 密码强度对比:")
    print("-" * 30)

    test_passwords = [
        "123456",
        "password",
        "Password1",
        "P@ssw0rd",
        "MySecret2023!",
        gen.generate_password(16)
    ]

    for pwd in test_passwords:
        strength = gen.check_strength(pwd)
        print(f"{pwd:<20} -> {strength}")

    print(f"\n5. 批量密码生成:")
    print("-" * 30)

    print("生成5个12位强密码:")
    for i in range(5):
        pwd = gen.generate_password(12)
        strength = gen.check_strength(pwd)
        print(f"{i+1}. {pwd} ({strength})")

    print(f"\n6. 不同场景密码建议:")
    print("-" * 30)

    scenarios = [
        {"name": "网银密码", "length": 16, "use_symbols": True},
        {"name": "邮箱密码", "length": 14, "use_symbols": True},
        {"name": "社交媒体", "length": 12, "use_symbols": False},
        {"name": "WiFi密码", "length": 15, "use_symbols": False},
        {"name": "手机解锁", "length": 6, "use_lower": False, "use_upper": False}
    ]

    for scenario in scenarios:
        name = scenario.pop("name")
        pwd = gen.generate_password(**scenario)
        strength = gen.check_strength(pwd)
        print(f"{name:<10}: {pwd:<18} ({strength})")

    print(f"\n7. 安全提示:")
    print("-" * 30)
    print("• 使用至少12位字符")
    print("• 包含大小写字母、数字和符号")
    print("• 不要使用个人信息")
    print("• 不同网站使用不同密码")
    print("• 定期更换重要密码")
    print("• 启用双因素认证")

def speed_test():
    """性能测试"""
    gen = PasswordGenerator()

    print(f"\n8. 性能测试:")
    print("-" * 30)

    # 测试生成速度
    start_time = time.time()
    passwords = []
    for _ in range(1000):
        pwd = gen.generate_password(12)
        passwords.append(pwd)

    end_time = time.time()
    duration = end_time - start_time

    print(f"生成1000个密码用时: {duration:.3f}秒")
    print(f"平均每个密码: {duration/1000*1000:.3f}毫秒")
    print(f"生成速度: {1000/duration:.0f}个/秒")

    # 检查重复率
    unique_count = len(set(passwords))
    duplicate_rate = (1000 - unique_count) / 1000 * 100
    print(f"重复率: {duplicate_rate:.2f}% ({1000-unique_count}/1000)")

def interactive_demo():
    """交互式演示"""
    gen = PasswordGenerator()

    print(f"\n9. 快速生成器:")
    print("-" * 30)

    # 预设配置
    presets = {
        "1": {"length": 12, "desc": "标准密码"},
        "2": {"length": 16, "desc": "强密码"},
        "3": {"length": 8, "use_symbols": False, "desc": "简单密码"},
        "4": {"words": 4, "type": "phrase", "desc": "密码短语"}
    }

    print("预设选项:")
    for key, config in presets.items():
        print(f"{key}. {config['desc']}")

    # 自动选择一些选项进行演示
    for choice in ["1", "2", "4"]:
        if choice in presets:
            config = presets[choice].copy()
            desc = config.pop("desc")

            if config.get("type") == "phrase":
                config.pop("type")
                result = gen.generate_passphrase(**config)
            else:
                result = gen.generate_password(**config)

            strength = gen.check_strength(result)
            print(f"\n{desc}: {result} ({strength})")

def save_passwords_demo():
    """密码保存演示"""
    print(f"\n10. 密码管理演示:")
    print("-" * 30)

    gen = PasswordGenerator()

    # 模拟保存的密码数据
    saved_passwords = []

    services = ["Gmail", "Facebook", "GitHub", "Amazon", "PayPal"]

    for service in services:
        pwd = gen.generate_password(12)
        strength = gen.check_strength(pwd)

        saved_passwords.append({
            "service": service,
            "password": pwd,
            "strength": strength,
            "created": "2024-01-15"
        })

    print("模拟密码库:")
    print(f"{'服务':<10} {'密码':<18} {'强度':<8} {'创建日期'}")
    print("-" * 50)

    for entry in saved_passwords:
        print(f"{entry['service']:<10} {entry['password']:<18} {entry['strength']:<8} {entry['created']}")

    # 安全统计
    strong_count = sum(1 for p in saved_passwords if p['strength'] in ['强', '很强', '极强'])
    print(f"\n安全统计: {strong_count}/{len(saved_passwords)} 个密码达到强密码标准")

def main():
    """主函数"""
    print("启动密码生成器演示...")
    time.sleep(1)

    # 运行所有演示
    demo_all_features()
    speed_test()
    interactive_demo()
    save_passwords_demo()

    print(f"\n" + "=" * 50)
    print("演示完成！密码生成器功能全部正常")
    print("建议: 使用16位包含各种字符的密码获得最佳安全性")
    print("=" * 50)

if __name__ == "__main__":
    main()