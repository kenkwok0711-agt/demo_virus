# 偽病毒 - 數字瘋狂亂跳版（純教學、無害）
# 存成 fake_virus.py 然後用終端機執行 python fake_virus.py

import os
import time
import random
import sys

# 讓 Windows 也能顯示顏色（新版 Windows Terminal 支援）
os.system('')  # 只是為了讓 ANSI 碼在 Windows 生效

# 一些顏色代碼
COLORS = [
    "\033[91m",  # 紅
    "\033[92m",  # 綠
    "\033[93m",  # 黃
    "\033[94m",  # 藍
    "\033[95m",  # 紫
    "\033[96m",  # 青
    "\033[97m",  # 白
]

RESET = "\033[0m"
CLEAR = "\033[2J\033[H"   # 清屏 + 移到左上角

def scary_number():
    """產生一個看起來很亂的數字字串"""
    length = random.randint(8, 30)
    s = ""
    for _ in range(length):
        if random.random() < 0.15:
            s += random.choice(["ERROR", "0xDEAD", "FFFF", " segfault", "!@#$%"])
        else:
            s += str(random.randint(0, 9))
    return s

try:
    print(CLEAR)
    print("\033[91m" + "═"*70)
    print("   SYSTEM COMPROMISED - DATA CORRUPTION DETECTED")
    print("   系統已被入侵 - 資料損毀中...".center(70))
    print("═"*70 + RESET + "\n")

    frame = 0
    while True:
        print(CLEAR, end="")  # 每幀先清屏

        # 標題閃爍
        color = COLORS[frame % len(COLORS)]
        print(color + "VIRUS ACTIVE - ENCRYPTING FILES...".center(80) + RESET)
        print(color + "請勿關閉視窗  資料即將永久遺失".center(80) + RESET + "\n")

        # 亂數狂跳區塊
        for _ in range(18):  # 行數
            indent = " " * random.randint(0, 40)
            num = scary_number()
            c = random.choice(COLORS)
            glitch = random.choice(["", "█", "▒", "░", "ERROR 0x" + hex(random.randint(0,999999))[2:].upper()])
            print(indent + c + num + "  " + glitch + RESET)

        # 右下角倒數/假進度
        progress = frame % 101
        bar = "█" * (progress // 5) + "░" * (20 - progress // 5)
        print("\n" * 5)
        print("  " * 10 + f"加密進度: [{bar}] {progress}%".center(80))

        # 偶爾出現的假錯誤訊息
        if random.random() < 0.25:
            print("\033[101m\033[30m" + " CRITICAL ERROR 0xC000021A  ".center(80) + RESET)

        sys.stdout.flush()
        time.sleep(0.08 + random.random() * 0.12)  # 亂一點的幀率

        frame += 1

except KeyboardInterrupt:
    print(CLEAR)
    print("\n\033[92m" + "模擬已手動終止".center(80) + RESET)
    print("這只是個無害的視覺效果示範程式～\n")
    time.sleep(1)