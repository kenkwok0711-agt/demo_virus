# Matrix 彈出視窗偽病毒 - 全綠數字雨 + 假入侵訊息
# 存成 matrix_popup.py
# 執行：python matrix_popup.py
# 按 ESC 或關閉視窗結束

import tkinter as tk
from tkinter import font
import random
import time

# 可用的字符（Matrix 常用片假名 + 數字 + 英文）
CHARS = list("アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン" +
             "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%^&*()_+-=[]{}|;:,.<>?/\\~`")

class MatrixRain:
    def __init__(self, root):
        self.root = root
        self.root.title("SYSTEM COMPROMISED")
        self.root.attributes('-fullscreen', True)  # 全螢幕
        self.root.configure(bg='black')
        self.root.bind('<Escape>', lambda e: self.root.quit())  # 按 ESC 結束

        # 取得螢幕大小
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()

        # Canvas 畫布（用來畫文字）
        self.canvas = tk.Canvas(self.root, bg='black', highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)

        # 字型（用等寬字型看起來更像終端）
        try:
            self.font = font.Font(family="Courier", size=14)  # Windows/Linux 常用
        except:
            self.font = font.Font(family="Menlo", size=14)   # macOS 常用

        # 每列雨滴的資訊：x位置、現在掉到哪一行、速度、長度、字符列表
        self.drops = []
        self.column_width = 20   # 每列寬度（像素）
        self.row_height = 20     # 每行高度

        self.columns = self.width // self.column_width + 1
        self.rows = self.height // self.row_height + 1

        self.init_drops()

        # 假的入侵標題（偶爾閃）
        self.warning_id = None
        self.show_warning()

        # 開始動畫
        self.animate()

    def init_drops(self):
        self.drops = []
        for i in range(self.columns):
            # 每列雨滴從畫面上方外面開始
            length = random.randint(10, 40)
            speed = random.uniform(0.8, 2.2)
            head_y = random.randint(-self.rows * 2, -10)  # 從上面掉下來
            chars = [random.choice(CHARS) for _ in range(length + 20)]
            self.drops.append({
                'x': i * self.column_width,
                'y': head_y,
                'speed': speed,
                'length': length,
                'chars': chars,
                'head_index': 0
            })

    def draw_drop(self, drop):
        x = drop['x']
        y_base = drop['y'] * self.row_height

        for i in range(drop['length']):
            y = y_base - i * self.row_height
            if y < 0 or y > self.height:
                continue

            # 頭部最亮，尾巴漸暗
            if i == 0:
                color = "#00FF00"          # 亮綠
                alpha = 1.0
            elif i < drop['length'] // 2:
                color = "#008800"          # 中綠
                alpha = 0.7
            else:
                color = "#004400"          # 暗綠
                alpha = 0.4

            char = drop['chars'][(drop['head_index'] + i) % len(drop['chars'])]

            # 畫文字
            self.canvas.create_text(
                x + self.column_width//2, y + self.row_height//2,
                text=char,
                font=self.font,
                fill=color,
                anchor='center'
            )

    def animate(self):
        self.canvas.delete("all")  # 清空上一幀

        for drop in self.drops:
            self.draw_drop(drop)
            drop['y'] += drop['speed']

            # 掉到底部 → 重置到頂部並隨機新長度/速度
            if drop['y'] > self.rows + drop['length']:
                drop['y'] = random.randint(-self.rows, -10)
                drop['length'] = random.randint(10, 40)
                drop['speed'] = random.uniform(0.8, 2.2)
                drop['chars'] = [random.choice(CHARS) for _ in range(drop['length'] + 20)]

        self.root.after(50, self.animate)  # 每 50ms 更新一次（可調快慢）

    def show_warning(self):
        # 偶爾顯示假警告文字
        if random.random() < 0.03:  # 大約每幾秒有機會出現
            texts = [
                "SYSTEM INTRUSION DETECTED",
                "FILES BEING ENCRYPTED...",
                "YOU ARE NOT ALONE",
                "ACCESS DENIED - MATRIX ACTIVE",
                "TRACE IN PROGRESS..."
            ]
            text = random.choice(texts)
            x = random.randint(100, self.width - 400)
            y = random.randint(100, self.height - 200)

            self.canvas.create_text(
                x, y,
                text=text,
                font=font.Font(family="Courier", size=24, weight="bold"),
                fill="#00FF41",
                tags="warning"
            )
            # 1.5 秒後淡出
            self.root.after(1500, lambda: self.canvas.delete("warning"))

        self.root.after(800, self.show_warning)  # 每 0.8 秒檢查一次是否顯示警告

if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixRain(root)
    root.mainloop()