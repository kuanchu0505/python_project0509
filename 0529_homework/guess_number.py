import random
import tkinter as tk
from tkinter import messagebox

MIN_START = 1
MAX_START = 100
MAX_CHANCES = 7

secret_number = random.randint(MIN_START, MAX_START)
min_value = MIN_START
max_value = MAX_START
guessed_count = 0

window = tk.Tk()
window.title("終極密碼 視窗挑戰版")
window.geometry("400x320")
window.resizable(False, False)


def reset_game():
    global secret_number, min_value, max_value, guessed_count
    secret_number = random.randint(MIN_START, MAX_START)
    min_value = MIN_START
    max_value = MAX_START
    guessed_count = 0
    title_label.config(text="【 終極密碼 】")
    range_label.config(text=f"目前範圍：{min_value} ~ {max_value}")
    hp_label.config(text=f"❤️ 剩餘生命：{MAX_CHANCES} 次", fg="red")
    result_label.config(text="提示：請在上方輸入數字開始遊戲。", fg="black")
    entry.delete(0, tk.END)
    entry.focus_set()


def check_guess(event=None):
    global min_value, max_value, guessed_count, secret_number
    user_input = entry.get().strip()

    if not user_input or not user_input.isdigit():
        messagebox.showwarning("提示", "請輸入 1~100 之間的純整數數字！")
        entry.delete(0, tk.END)
        entry.focus_set()
        return

    guess = int(user_input)

    if guess < min_value or guess > max_value:
        messagebox.showwarning("警告", f"請輸入提示範圍內 ({min_value} ~ {max_value}) 的數字！")
        entry.delete(0, tk.END)
        entry.focus_set()
        return

    guessed_count += 1
    remaining = MAX_CHANCES - guessed_count

    if guess == secret_number:
        messagebox.showinfo("🎉 恭喜通關", "太厲害了！你猜中了。")
        reset_game()
        return

    if remaining <= 0:
        messagebox.showerror("💀 Game Over", "生命值歸零！你輸了。")
        reset_game()
        return

    if guess < secret_number:
        min_value = guess 
        result_label.config(text="🔍 提示：太小囉！再大一點。", fg="blue")
    else:
        max_value = guess 
        result_label.config(text="🔍 提示：太大囉！再小一點。", fg="purple")

    range_label.config(text=f"目前範圍：{min_value} ~ {max_value}")
    hp_label.config(text=f"❤️ 剩餘生命：{remaining} 次", fg="red")

    if min_value == max_value:
        messagebox.showinfo("🎉 恭喜通關", "答案已經鎖定，你成功了！")
        reset_game()
        return

    entry.delete(0, tk.END)
    entry.focus_set()


title_label = tk.Label(window, text="【 終極密碼 】", font=("Arial", 20, "bold"), pady=10)
title_label.pack()

range_label = tk.Label(window, text=f"目前範圍：{min_value} ~ {max_value}", font=("Arial", 16), pady=5)
range_label.pack()

hp_label = tk.Label(window, text=f"❤️ 剩餘生命：{MAX_CHANCES} 次", font=("Arial", 14), fg="red", pady=5)
hp_label.pack()

input_frame = tk.Frame(window, pady=10)
input_frame.pack()

entry = tk.Entry(input_frame, font=("Arial", 14), width=12, justify="center")
entry.pack(side=tk.LEFT, padx=5)
entry.bind("<Return>", check_guess)

btn_submit = tk.Button(input_frame, text="送出猜測", font=("Arial", 12), command=check_guess)
btn_submit.pack(side=tk.LEFT, padx=5)

result_label = tk.Label(window, text="提示：請在上方輸入數字開始遊戲。", font=("Arial", 12), pady=15)
result_label.pack()

entry.focus_set()
window.mainloop()