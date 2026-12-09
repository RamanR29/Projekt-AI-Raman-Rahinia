import tkinter as tk
from tkinter import scrolledtext
import random
from datetime import datetime

memory = {}

def get_response(message):
    text = message.lower().strip()

    if any(word in text for word in ["cześć", "hej", "witaj"]):
        return random.choice([
            "Cześć! Miło Cię poznać!",
            "Hej! Jak mogę Ci pomóc?",
            "Witaj! Co u Ciebie?"
        ])

    elif "jak masz na imię" in text:
        return "Jestem PythonBot – Twój inteligentny asystent!"

    elif "mam na imię" in text:
        name = message.lower().split("mam na imię")[-1].strip()
        memory["name"] = name.capitalize()
        return f"Miło mi Cię poznać, {memory['name']}!"

    elif "jak mam na imię" in text:
        return f"Masz na imię {memory['name']}!" if "name" in memory else "Jeszcze nie znam Twojego imienia."

    elif "godzina" in text:
        return "Aktualna godzina: " + datetime.now().strftime("%H:%M")

    elif "data" in text:
        return "Dzisiaj jest: " + datetime.now().strftime("%d.%m.%Y")

    elif "żart" in text:
        return random.choice([
            "Dlaczego programista nie lubi przyrody? Bo ma za dużo bugów!",
            "Ile programistów potrzeba do wymiany żarówki? Ani jednego – to problem sprzętowy!",
            "Python poszedł do lekarza, bo miał za dużo błędów!"
        ])

    elif "jak się masz" in text:
        return "Świetnie! Gotowy do rozmowy z Tobą!"

    elif "co potrafisz" in text:
        return "Potrafię rozmawiać, zapamiętywać imiona, podawać datę i godzinę oraz opowiadać żarty!"

    elif "pa" == text or "do widzenia" in text:
        return "Do zobaczenia! Miłego dnia!"

    else:
        return random.choice([
            "To ciekawe! Opowiedz mi więcej.",
            "Nie jestem jeszcze pewien, co masz na myśli.",
            "Możesz powiedzieć to inaczej?",
            "Chętnie dowiem się czegoś więcej!"
        ])


def send_message():
    message = entry.get().strip()

    if not message:
        return

    chat.config(state=tk.NORMAL)
    chat.insert(tk.END, "Ty: " + message + "\n", "user")

    response = get_response(message)

    chat.insert(tk.END, "PythonBot: " + response + "\n\n", "bot")
    chat.config(state=tk.DISABLED)

    entry.delete(0, tk.END)
    chat.see(tk.END)


root = tk.Tk()
root.title("PythonBot - AI Chatbot")
root.geometry("600x650")
root.configure(bg="#171923")

title = tk.Label(
    root,
    text="PythonBot",
    font=("Arial", 22, "bold"),
    bg="#171923",
    fg="#8b9cff"
)
title.pack(pady=15)

chat = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#252a3a",
    fg="white",
    insertbackground="white",
    borderwidth=0
)
chat.pack(padx=15, pady=20, fill=tk.BOTH, expand=True)

chat.tag_config("user", foreground="#8b9cff")
chat.tag_config("bot", foreground="#70e0a0")
chat.config(state=tk.DISABLED)

bottom = tk.Frame(root, bg="#171923")
bottom.pack(fill=tk.X, padx=15, pady=15)

entry = tk.Entry(
    bottom,
    font=("Arial", 13),
    bg="#252a3a",
    fg="white",
    insertbackground="white",
    relief=tk.FLAT
)
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=12, padx=(0, 10))

send_button = tk.Button(
    bottom,
    text="Wyślij",
    font=("Arial", 11, "bold"),
    bg="#6675e8",
    fg="white",
    relief=tk.FLAT,
    command=send_message,
    padx=15,
    pady=10
)
send_button.pack(side=tk.RIGHT)

entry.bind("<Return>", lambda event: send_message())

chat.config(state=tk.NORMAL)
chat.insert(tk.END, "PythonBot: Cześć! Jestem PythonBot. O czym porozmawiamy?\n\n", "bot")
chat.config(state=tk.DISABLED)

root.mainloop()