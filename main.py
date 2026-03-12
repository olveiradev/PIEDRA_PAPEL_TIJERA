import tkinter as tk
import random

def determinar_ganador(eleccion_usuario, eleccion_cpu):
    if eleccion_usuario == eleccion_cpu:
        return "Empate"
    
    if (eleccion_usuario == "Piedra" and eleccion_cpu == "Tijera") or \
       (eleccion_usuario == "Papel" and eleccion_cpu == "Piedra") or \
       (eleccion_usuario == "Tijera" and eleccion_cpu == "Papel"):
        return "¡Ganaste!"
    else:
        return "¡Perdiste!"

def jugar(eleccion_usuario):
    opciones = ["Piedra", "Papel", "Tijera"]
    eleccion_cpu = random.choice(opciones)
    
    resultado = determinar_ganador(eleccion_usuario, eleccion_cpu)
    
    lbl_eleccion_usuario.config(text=f"Tú elegiste:\n{emojis[eleccion_usuario]}\n{eleccion_usuario}")
    lbl_eleccion_cpu.config(text=f"CPU eligió:\n{emojis[eleccion_cpu]}\n{eleccion_cpu}")
    
    if resultado == "¡Ganaste!":
        lbl_resultado.config(text=resultado, fg="#4caf50") # Verde
    elif resultado == "¡Perdiste!":
        lbl_resultado.config(text=resultado, fg="#f44336") # Rojo
    else:
        lbl_resultado.config(text=resultado, fg="#ffeb3b") # Amarillo

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Piedra, Papel o Tijera")
ventana.geometry("500x500")
ventana.configure(bg="#2d2d2d")
ventana.resizable(False, False)

# Emojis y colores
emojis = {
    "Piedra": "🪨",
    "Papel": "📄",
    "Tijera": "✂️"
}

# Título
lbl_titulo = tk.Label(ventana, text="Piedra, Papel o Tijera", font=("Segoe UI", 24, "bold"), bg="#2d2d2d", fg="white")
lbl_titulo.pack(pady=30)

# Marco para los botones
frame_botones = tk.Frame(ventana, bg="#2d2d2d")
frame_botones.pack(pady=10)

# Estilo de botones
btn_style = {
    "font": ("Segoe UI", 16),
    "width": 8,
    "height": 3,
    "bg": "#3e3e3e",
    "fg": "white",
    "activebackground": "#5a5a5a",
    "activeforeground": "white",
    "bd": 0,
    "cursor": "hand2"
}

btn_piedra = tk.Button(frame_botones, text=f"🪨\nPiedra", command=lambda: jugar("Piedra"), **btn_style)
btn_piedra.grid(row=0, column=0, padx=15)

btn_papel = tk.Button(frame_botones, text=f"📄\nPapel", command=lambda: jugar("Papel"), **btn_style)
btn_papel.grid(row=0, column=1, padx=15)

btn_tijera = tk.Button(frame_botones, text=f"✂️\nTijera", command=lambda: jugar("Tijera"), **btn_style)
btn_tijera.grid(row=0, column=2, padx=15)

# Marco para los resultados
frame_resultados = tk.Frame(ventana, bg="#2d2d2d")
frame_resultados.pack(pady=30)

lbl_eleccion_usuario = tk.Label(frame_resultados, text="Tú elegiste:\n-\n", font=("Segoe UI", 14), bg="#2d2d2d", fg="#a0a0a0", width=15)
lbl_eleccion_usuario.grid(row=0, column=0, padx=20)

lbl_eleccion_cpu = tk.Label(frame_resultados, text="CPU eligió:\n-\n", font=("Segoe UI", 14), bg="#2d2d2d", fg="#a0a0a0", width=15)
lbl_eleccion_cpu.grid(row=0, column=1, padx=20)

# Etiqueta de resultado final
lbl_resultado = tk.Label(ventana, text="¡Elige una opción!", font=("Segoe UI", 24, "bold"), bg="#2d2d2d", fg="white")
lbl_resultado.pack(pady=10)

ventana.mainloop()
