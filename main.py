import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime
import os
import sys
current_dir = os.path.dirname(os.path.abspath(__file__))

# Фиксированное имя файла
DATA_FILE = os.path.join(current_dir, "data.json")
entries_list = []


def validate_input():
    """Проверка данных (Пункт 5)"""
    try:
        datetime.strptime(entry_date.get(), "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Ошибка", "Формат даты должен быть ГГГГ-ММ-ДД")
        return False
    try:
        float(entry_temp.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Температура должна быть числом")
        return False
    if not entry_desc.get().strip():
        messagebox.showerror("Ошибка", "Введите описание погоды")
        return False
    return True

def refresh_display(filter_mode=None):
    """Обновление списка на экране (Пункт 3)"""
    listbox.delete(0, tk.END)
    
    to_show = entries_list
    if filter_mode == "warm":
        to_show = [i for i in entries_list if i['temp'] > 10]
    elif filter_mode == "today":
        today_str = datetime.now().strftime("%Y-%m-%d")
        to_show = [i for i in entries_list if i['date'] == today_str]

    for i in to_show:
        txt = f"[{i['date']}] {i['temp']}°C | {i['desc']} | Осадки: {i['precip']}"
        listbox.insert(tk.END, txt)

def add_to_list():
    """Добавление в память программы (Пункт 2)"""
    if validate_input():
        new_entry = {
            "date": entry_date.get(),
            "temp": float(entry_temp.get()),
            "desc": entry_desc.get(),
            "precip": "Да" if var_precip.get() == 1 else "Нет"
        }
        entries_list.append(new_entry)
        refresh_display()
        # Очистка полей
        entry_temp.delete(0, tk.END)
        entry_desc.delete(0, tk.END)

def save_to_file():
    """Сохранение В файл data.json (Пункт 4)"""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(entries_list, f, ensure_ascii=False, indent=4)
        messagebox.showinfo("Файл", f"Данные записаны в {DATA_FILE}")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")

def load_from_file():
    """Загрузка ИЗ файла data.json (Пункт 4)"""
    global entries_list
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                entries_list = json.load(f)
            refresh_display()
            messagebox.showinfo("Файл", f"Данные загружены из {DATA_FILE}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка чтения: {e}")
    else:
        messagebox.showwarning("Файл", "Файл data.json еще не создан")

# --- Интерфейс
root = tk.Tk()
root.title("Дневник погоды")
root.geometry("500x600")

tk.Label(root, text="Дата (ГГГГ-ММ-ДД):").pack()
entry_date = tk.Entry(root)
entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
entry_date.pack()

tk.Label(root, text="Температура:").pack()
entry_temp = tk.Entry(root)
entry_temp.pack()

tk.Label(root, text="Описание:").pack()
entry_desc = tk.Entry(root)
entry_desc.pack()

var_precip = tk.IntVar()
tk.Checkbutton(root, text="Есть осадки", variable=var_precip).pack()

tk.Button(root, text="Добавить в таблицу", command=add_to_list, bg="lightgray").pack(pady=5)

# Блок работы с JSON
tk.Frame(root, height=2, bd=1, relief=tk.SUNKEN).pack(fill=tk.X, padx=5, pady=10)
tk.Button(root, text="СОХРАНИТЬ В DATA.JSON", command=save_to_file, bg="#c1ffc1").pack()
tk.Button(root, text="ЗАГРУЗИТЬ ИЗ DATA.JSON", command=load_from_file).pack(pady=5)

# Фильтры
filter_frame = tk.Frame(root)
filter_frame.pack(pady=10)
tk.Button(filter_frame, text="Т > 10°C", command=lambda: refresh_display("warm")).pack(side=tk.LEFT, padx=2)
tk.Button(filter_frame, text="Сегодня", command=lambda: refresh_display("today")).pack(side=tk.LEFT, padx=2)
tk.Button(filter_frame, text="Сброс", command=lambda: refresh_display()).pack(side=tk.LEFT, padx=2)

# Список
listbox = tk.Listbox(root, width=60, height=12)
listbox.pack(padx=10, pady=10)

root.mainloop()