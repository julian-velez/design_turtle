import turtle  # Importa la librería turtle para hacer gráficos

# Crea el objeto tortuga (el "lápiz" que dibuja)
t = turtle.Turtle()

t.speed(0)  # Velocidad máxima de dibujo
turtle.bgcolor("black")  # Cambia el color de fondo a negro

# Lista de colores que se irán alternando
colors = ["cyan", "green", "lime", "orange", "purple", "crimson"]

length = 5   # Longitud inicial de cada línea
angle = 89   # Ángulo de giro (casi 90°, crea efecto espiral)

# Bucle que se repite 300 veces
for i in range(300):
    # Cambia el color en cada iteración usando módulo (%)
    # Esto hace que los colores se repitan en ciclo
    t.color(colors[i % len(colors)])
    
    t.width(2)  # Grosor de la línea
    
    t.forward(length)  # Avanza dibujando una línea
    
    t.right(angle)  # Gira a la derecha el ángulo definido
    
    length += 2  # Aumenta la longitud en cada paso (efecto expansión)

# Mantiene la ventana abierta hasta que el usuario la cierre
turtle.done()