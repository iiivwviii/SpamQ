#!/usr/bin/env python3
import tkinter as tk
import keyboard
import time
import threading

class SpamQ:
    def __init__(self, root):
        self.root = root
        self.root.title("Spam Q")
        self.root.geometry("300x200")

        self.interval = tk.IntVar(value=15)  # Интервал по умолчанию 15 мс
        self.press_w = tk.BooleanVar(value=False)  # Чекбокс для нажатия W

        self.label = tk.Label(root, text="Интервал (мс):")
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, textvariable=self.interval)
        self.entry.pack(pady=10)

        # Чекбокс для нажатия W
        self.checkbox = tk.Checkbutton(root, text="Нажимать W", variable=self.press_w)
        self.checkbox.pack(pady=10)

        self.status_label = tk.Label(root, text="Ожидание нажатия TAB...")
        self.status_label.pack(pady=10)

        self.spamming = False

        # Запуск отслеживания клавиатуры
        keyboard.on_press_key("tab", self.on_press)
        keyboard.on_release_key("tab", self.on_release)

        # Обработчик закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_press(self, event):
        # Запускаем спам при нажатии TAB
        print(f"Нажата клавиша: {event.name}")
        if event.name == 'i':
        	return 0
        if not self.spamming:
            self.spamming = True
            self.status_label.config(text="Спам Q активен")
            threading.Thread(target=self.spam_q, daemon=True).start()

    def on_release(self, event):
        # Останавливаем спам при отпускании TAB
        if self.spamming:
            self.spamming = False
            self.status_label.config(text="Ожидание нажатия TAB...")

    def spam_q(self):
        # Спам клавишами W и Q
        while self.spamming:
            if self.press_w.get():
                keyboard.press_and_release('w')
            keyboard.press_and_release('q')
            time.sleep(self.interval.get() / 1000)

    def on_close(self):
        # Остановка отслеживания клавиатуры и завершение программы
        keyboard.unhook_all()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = SpamQ(root)
    root.mainloop()
