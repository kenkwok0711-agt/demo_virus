# Matrix 風格偽病毒 - 全綠字雨版
# 存成 matrix_fake.py 然後 python matrix_fake.py 執行
# 按 Ctrl+C 結束

import os
import random
import time
import sys

# 讓 Windows 終端也能顯示顏色（新版 Windows Terminal 支援）
os.system('')

# Matrix 經典綠色 + 不同亮度
GREEN = "\033[32m"
GREEN_BRIGHT = "\033[92m"
GREEN_DIM = "\033[2;32m"
RESET = "\033[0m"
CLEAR = "\033[2J\033[H"

# 可用的「雨」字符（類似 Matrix 的亂碼感）
CHARS = list("01abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%^&*()_+-=[]{}|;:,.<>?/\\~`")

# 畫面寬度（自動偵測或固定）
try:
    COLUMNS, _ = os.get_terminal_size()
except:
    COLUMNS = 80

# 每列的「雨滴」物件：位置、速度、長度、當前字符
drops = []

def init_drops():
    global drops
    drops = []
    for _ in range(COLUMNS // 2):  # 大約一半欄位有雨滴
        drops.append({
            'col': random.randint(0, COLUMNS-1),
            'row': random.randint(-20, -1),     # 從畫面上方外面開始
            'speed': random.uniform(0.8, 2.5),
            'length': random.randint(8, 25),
            'head_char': random.choice(CHARS),
            'tail_chars': [random.choice(CHARS) for _ in range(30)]
        })

def update_and_draw():
    print(CLEAR, end='')

    # 畫面頂端假標題（偶爾閃）
    if random.random() < 0.04:
        print(GREEN_BRIGHT + "  SYSTEM ACCESS GRANTED  ".center(COLUMNS) + RESET)
    elif random.random() < 0.03:
        print(GREEN_DIM + "  TRACE DETECTED - 00:13:37  ".center(COLUMNS) + RESET)

    # 畫雨
    for drop in drops:
        # 頭（最亮）
        if drop['row'] >= 0 and drop['row'] < 40:  # 只畫在畫面內
            head_row = drop['row']
            print(f"\033[{head_row+1};{drop['col']+1}H{GREEN_BRIGHT}{drop['head_char']}{RESET}", end='')

        # 尾巴（漸暗）
        for i in range(1, drop['length']):
            tail_row = drop['row'] - i
            if tail_row >= 0 and tail_row < 40:
                brightness = GREEN_DIM if i > drop['length']//2 else GREEN
                char = drop['tail_chars'][i % len(drop['tail_chars'])]
                print(f"\033[{tail_row+1};{drop['col']+1}H{brightness}{char}{RESET}", end='')

    # 更新雨滴位置
    for drop in drops:
        drop['row'] += drop['speed']
        # 到底部就重生到頂部
        if drop['row'] - drop['length'] > 40:
            drop['row'] = random.randint(-30, -5)
            drop['col'] = random.randint(0, COLUMNS-1)
            drop['head_char'] = random.choice(CHARS)
            drop['tail_chars'] = [random.choice(CHARS) for _ in range(30)]

    sys.stdout.flush()

# 主迴圈
try:
    init_drops()
    print(CLEAR)
    print(GREEN + "進入 Matrix... 按 Ctrl+C 逃離".center(COLUMNS) + RESET + "\n")

    frame = 0
    while True:
        update_and_draw()
        time.sleep(0.05)  # 調整這個數字：越小越快越閃

        # 偶爾重置部分雨滴，增加動態感
        if frame % 40 == 0:
            random.shuffle(drops)
            for i in range(len(drops)//4):
                drops[i]['row'] = random.randint(-40, -10)

        frame += 1

except KeyboardInterrupt:
    print(CLEAR)
    print(GREEN + "\n你醒來了... 這只是模擬。".center(COLUMNS) + RESET)
    print("（純娛樂用的 Matrix 風格螢幕保護程式）\n")
    time.sleep(1.5)