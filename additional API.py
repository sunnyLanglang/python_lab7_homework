import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO

# API 配置
API_URL = "https://nekos.best/api/v2/neko"  # 获取随机 neko 图片的端点
TIMEOUT = 15  # 请求超时时间（秒）

def fetch_random_image():
    """从 nekos.best 获取随机图片并显示在 label 上"""
    try:
        # 第一步：获取图片信息的 JSON
        resp_info = requests.get(API_URL, timeout=TIMEOUT)
        resp_info.raise_for_status()
        data = resp_info.json()
        img_url = data['results'][0]['url']  # 提取图片 URL

        # 第二步：下载图片数据
        resp_img = requests.get(img_url, timeout=TIMEOUT)
        resp_img.raise_for_status()
        img_data = resp_img.content

        # 使用 PIL 打开图片并调整大小（可选）
        pil_image = Image.open(BytesIO(img_data))
        pil_image = pil_image.resize((400, 400), Image.Resampling.LANCZOS)

        # 转换为 tkinter 可用的 PhotoImage 对象
        global current_image  # 必须保持引用，否则图片不会显示
        current_image = ImageTk.PhotoImage(pil_image)

        # 更新 label 显示新图片
        image_label.config(image=current_image)
        # 同时清除可能的错误信息
        image_label.config(text='')

    except requests.exceptions.RequestException as e:
        print(f"网络请求错误: {e}")
        image_label.config(image='', text=f"加载失败，请重试\n{str(e)[:50]}")
    except Exception as e:
        print(f"处理图片时出错: {e}")
        image_label.config(image='', text=f"图片错误\n{str(e)[:50]}")

# 创建主窗口
window = tk.Tk()
window.title("随机图片生成器 (nekos.best)")
window.geometry("500x550")

# 显示图片的 Label
image_label = tk.Label(
    window,
    text="点击下方按钮加载图片",
    font=("Arial", 14),
    bg="#f0f0f0"
)
image_label.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

# 按钮
load_button = tk.Button(
    window,
    text="Next Page",
    command=fetch_random_image,
    font=("Arial", 14),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=5
)
load_button.pack(pady=10)

# 启动时自动加载第一张图片
fetch_random_image()

# 运行主循环
window.mainloop()