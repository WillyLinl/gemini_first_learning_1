import sys
import platform

# 這是你的第一個變數
name = "Wizar"

# 使用 f-string (Python 最強的格式化字串) 來輸出
print("=" * 30)
print(f"🚀 Hello, {name}! 歡迎來到 Python 大師之路")
print(f"🐍 目前 Python 版本: {sys.version.split()[0]}")
print(f"💻 執行系統: {platform.system()} (WSL Linux)")
print("=" * 30)