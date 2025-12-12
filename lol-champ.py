import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk

VERSIONS_URL = "https://ddragon.leagueoflegends.com/api/versions.json"
CHAMPION_LIST_URL = "https://ddragon.leagueoflegends.com/cdn/{version}/data/{locale}/champion.json"

def cargar_campeones():
    try:
        resp = requests.get(VERSIONS_URL, timeout=10)
        resp.raise_for_status()
        versions = resp.json()
        latest_version = versions[0]

        url = CHAMPION_LIST_URL.format(version=latest_version, locale="en_US")
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()

        champs_dict = data.get("data", {})
        characters = [info.get("name", key) for key, info in champs_dict.items()]
        characters.sort(key=str.lower)
        return characters

    except Exception as e:
        messagebox.showerror("Error", f"No se pudo cargar lista de campeones:\n{e}")
        return []

def buscar():
    letra = entry_letra.get().strip()
    if len(letra) > 1:
        messagebox.showwarning("hijo de puta", "solo una letra hermano")
        return
    if letra == "":
        messagebox.showwarning("tú eres tonto", "pero pon una letra")
        return

    global filtrados
    filtrados = [c for c in campeones if letra.lower() in c.lower()]

    label_cantidad.config(text=f"Cantidad de personajes: {len(filtrados)}")

    if len(filtrados) == 0:
        label_resultado.config(text="")
        return

def mostrar():
    if not filtrados:
        messagebox.showinfo("Info", "busca primero")
        return

    try:
        num = int(entry_numero.get()) - 1
        if num < 0 or num >= len(filtrados):
            raise ValueError
        label_resultado.config(text=filtrados[num])
    except:
        messagebox.showerror("Error", "te has pasao")

root = tk.Tk()
root.title("LoL Champ Selector")

window_w, window_h = 800, 600
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
pos_x = int((screen_w - window_w) / 2)
pos_y = int((screen_h - window_h) / 2)
root.geometry(f"{window_w}x{window_h}+{pos_x}+{pos_y}")
root.resizable(False, False)

bg_image = Image.open("fondo.jpg")
bg_image = bg_image.resize((window_w, window_h), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(expand=True)
for i in range(3):
    frame.grid_columnconfigure(i, weight=1)

tk.Label(frame, text="Letra:").grid(row=0, column=0, padx=5, pady=8)
entry_letra = tk.Entry(frame)
entry_letra.grid(row=0, column=1, padx=5, pady=8)
btn_buscar = tk.Button(frame, text="Buscar", command=buscar)
btn_buscar.grid(row=0, column=2, padx=10, pady=8)

label_cantidad = tk.Label(frame, text="Cantidad de personajes: -")
label_cantidad.grid(row=1, column=0, columnspan=3, pady=12)

tk.Label(frame, text="Número:").grid(row=2, column=0, padx=5, pady=8)
entry_numero = tk.Entry(frame)
entry_numero.grid(row=2, column=1, padx=5, pady=8)
btn_mostrar = tk.Button(frame, text="Mostrar campeón", command=mostrar)
btn_mostrar.grid(row=2, column=2, padx=10, pady=8)

label_resultado = tk.Label(frame, text="", font=("Arial", 16), fg="red")
label_resultado.grid(row=3, column=0, columnspan=3, pady=16)

campeones = cargar_campeones()
filtrados = []

root.mainloop()
