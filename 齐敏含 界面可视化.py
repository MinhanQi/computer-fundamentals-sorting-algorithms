import tkinter as tk
from tkinter import ttk
import random
import time

class SortingVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("排序算法动态可视化对比")
        self.root.geometry("1000x650")
        
        self.data = []
        self.num_bars = 30
        self.is_sorting = False
        
        # 顶部控制
        self.control_frame = tk.Frame(self.root, pady=10)
        self.control_frame.pack(side=tk.TOP, fill=tk.X)
        
        tk.Label(self.control_frame, text="选择算法:", font=("Arial", 12)).pack(side=tk.LEFT, padx=(150, 5))
        self.algorithm_var = tk.StringVar(value="冒泡排序")
        self.algorithm_menu = ttk.Combobox(self.control_frame, textvariable=self.algorithm_var, 
                                           values=["冒泡排序", "选择排序", "插入排序"], 
                                           state="readonly", width=15, font=("Arial", 11))
        self.algorithm_menu.pack(side=tk.LEFT, padx=5)
        
        self.generate_btn = tk.Button(self.control_frame, text="生成随机数据", font=("Arial", 11), command=self.generate_data)
        self.generate_btn.pack(side=tk.LEFT, padx=20)
        
        self.start_btn = tk.Button(self.control_frame, text="开始排序", font=("Arial", 11, "bold"), 
                                   bg="#4CAF50", fg="white", width=10, command=self.start_sort)
        self.start_btn.pack(side=tk.LEFT, padx=10)
        
        self.status_label = tk.Label(self.control_frame, text="就绪", font=("Arial", 12), fg="blue")
        self.status_label.pack(side=tk.LEFT, padx=20)

        # 进度条
        self.progress = ttk.Progressbar(self.root, orient=tk.HORIZONTAL, length=100, mode='determinate')
        self.progress.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=10)

        # 画布
        self.canvas_width = 950
        self.canvas_height = 450
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="#F0F0F0", highlightthickness=1, highlightbackground="#CCCCCC")
        self.canvas.pack(pady=10)
        
        self.generate_data()

    def generate_data(self):
        if self.is_sorting: return
        self.data = [random.randint(10, self.canvas_height - 20) for _ in range(self.num_bars)]
        self.draw_bars()
        self.status_label.config(text="已生成新数据", fg="black")
        self.progress['value'] = 0

    def draw_bars(self, color_config=None):
        self.canvas.delete("all")
        bar_width = self.canvas_width / self.num_bars
        spacing = 2 
        
        for i, val in enumerate(self.data):
            x0 = i * bar_width + spacing
            y0 = self.canvas_height - val
            x1 = (i + 1) * bar_width - spacing
            y1 = self.canvas_height
            
            color = "#A9A9A9"
            if color_config and i in color_config:
                color = color_config[i]
                
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")

    def start_sort(self):
        if self.is_sorting: return
            
        self.is_sorting = True
        self.generate_btn.config(state=tk.DISABLED)
        self.start_btn.config(state=tk.DISABLED)
        
        algorithm = self.algorithm_var.get()
        self.status_label.config(text=f"正在执行: {algorithm}", fg="red")
        self.root.update()
        
        if algorithm == "冒泡排序":
            self.bubble_sort()
        elif algorithm == "选择排序":
            self.selection_sort()
        elif algorithm == "插入排序":
            self.insertion_sort()
            
        self.finish_sort()

    def finish_sort(self):
        self.draw_bars({i: "#4CAF50" for i in range(self.num_bars)})
        self.status_label.config(text="排序完成！", fg="green")
        self.is_sorting = False
        self.generate_btn.config(state=tk.NORMAL)
        self.start_btn.config(state=tk.NORMAL)

    # ================== 算法插入区 ==================

    def bubble_sort(self):
        # 在这里插入冒泡排序代码
        n = len(self.data)
        for i in range(n):
            for j in range(0, n-i-1):
                self.draw_bars({j: "#FFC107", j+1: "#FFC107"})
                self.root.update_idletasks()
                time.sleep(0.05)
                if self.data[j] > self.data[j+1]:
                    self.data[j], self.data[j+1] = self.data[j+1], self.data[j]
                    self.draw_bars({j: "#FF5722", j+1: "#FF5722"})
                    self.root.update_idletasks()
                    time.sleep(0.05)
            self.progress['value'] = ((i + 1) / n) * 100

    def selection_sort(self):
        # 在这里插入选择排序代码
        n = len(self.data)
        for i in range(n):
            min_idx = i
            for j in range(i+1, n):
                self.draw_bars({j: "#FFC107", min_idx: "#4CAF50"})
                self.root.update_idletasks()
                time.sleep(0.05)
                if self.data[j] < self.data[min_idx]:
                    min_idx = j
            if min_idx != i:
                self.data[i], self.data[min_idx] = self.data[min_idx], self.data[i]
                self.draw_bars({i: "#FF5722", min_idx: "#FF5722"})
                self.root.update_idletasks()
                time.sleep(0.1)
            self.progress['value'] = ((i + 1) / n) * 100

    def insertion_sort(self):
        # 在这里插入插入排序代码
        n = len(self.data)
        for i in range(1, n):
            key = self.data[i]
            j = i - 1
            self.draw_bars({i: "#FFC107"})
            self.root.update_idletasks()
            time.sleep(0.1)
            while j >= 0 and self.data[j] > key:
                self.data[j + 1] = self.data[j]
                self.draw_bars({j: "#FF5722", j+1: "#FFC107"})
                self.root.update_idletasks()
                time.sleep(0.05)
                j -= 1
            self.data[j + 1] = key
            self.draw_bars({j+1: "#4CAF50"}) 
            self.root.update_idletasks()
            time.sleep(0.05)
            self.progress['value'] = (i / (n - 1)) * 100

    # ==================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = SortingVisualizer(root)
    root.mainloop()