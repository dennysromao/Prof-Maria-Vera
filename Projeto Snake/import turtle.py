import random  # Importado para sortear a nova posição da comida
import turtle

# Configuração da tela
window = turtle.Screen()
window.title("Snake")
window.bgcolor("red")
window.setup(width=1200, height=600)
window.tracer(0)

# Cabeça da Cobra (antiga Raquete A)
cabeça = turtle.Turtle()
cabeça.speed(0)
cabeça.shape("circle")
cabeça.color("green")
cabeça.shapesize(stretch_wid=1.5, stretch_len=1.5)
cabeça.penup()
cabeça.goto(0, 0)

# Variáveis de direção (começa parada ou indo para algum lado)
cabeça.direcao = "stop"

# Comida
food = turtle.Turtle()
food.shape("circle")
food.shapesize(stretch_wid=1, stretch_len=1)
food.penup()
food.goto(200, 200)

# LISTA PARA GUARDAR OS SEGMENTOS DO CORPO
segmentos = []


# Funções de movimento modificadas para apenas mudar a DIREÇÃO
def ir_para_cima():
    if cabeça.direcao != "down":  # Evita que a cobra morda o próprio pescoço
        cabeça.direcao = "up"


def ir_para_baixo():
    if cabeça.direcao != "up":
        cabeça.direcao = "down"


def ir_para_direita():
    if cabeça.direcao != "left":
        cabeça.direcao = "right"


def ir_para_esquerda():
    if cabeça.direcao != "right":
        cabeça.direcao = "left"


# Função que efetivamente move a cabeça com base na direção atual
def mover():
    if cabeça.direcao == "up":
        y = cabeça.ycor()
        cabeça.sety(y + 30)  # Mudamos para 30 pois o tamanho do bloco é ~30px
    if cabeça.direcao == "down":
        y = cabeça.ycor()
        cabeça.sety(y - 30)
    if cabeça.direcao == "right":
        x = cabeça.xcor()
        cabeça.setx(x + 30)
    if cabeça.direcao == "left":
        x = cabeça.xcor()
        cabeça.setx(x - 30)


# Mapeamento do teclado
window.listen()
window.onkeypress(ir_para_cima, "w")
window.onkeypress(ir_para_baixo, "s")
window.onkeypress(ir_para_direita, "d")
window.onkeypress(ir_para_esquerda, "a")

# Loop principal do jogo
while True:
    window.update()

    # --- SISTEMA DE FRONTEIRAS (Teletransporte) ---
    if cabeça.ycor() > 290:
        cabeça.sety(0)
    elif cabeça.ycor() < -290:
        cabeça.sety(0)
    elif cabeça.xcor() > 590:
        cabeça.setx(-0)
    elif cabeça.xcor() < -590:
        cabeça.setx(0)

    # --- VERIFICA COLISÃO COM A COMIDA ---
    # Usamos o método .distance() do turtle, que é mais preciso que "=="
    if cabeça.distance(food) == 30:
        # Move a comida para um lugar aleatório
        x_aleatorio = random.randint(-28, 28) * 20
        y_aleatorio = random.randint(-14, 14) * 20
        food.goto(x_aleatorio, y_aleatorio)

        # Cria um novo segmento para o corpo
        novo_segmento = turtle.Turtle()
        novo_segmento.speed(0)
        novo_segmento.shape("square")
        novo_segmento.color("darkgreen")  # Um tom diferente para diferenciar
        novo_segmento.shapesize(stretch_wid=1.5, stretch_len=1.5)
        segmentos.append(novo_segmento)

    # --- MOVIMENTAÇÃO DO CORPO (Efeito Dominó) ---
    # Move os segmentos de trás para frente
    for i in range(len(segmentos) - 1, 0, -1):
        x_do_da_frente = segmentos[i - 1].xcor()
        y_do_da_frente = segmentos[i - 1].ycor()
        segmentos[i].goto(x_do_da_frente, y_do_da_frente)

    # Move o primeiro segmento para onde a cabeça está AGORA
    if len(segmentos) > 0:
        x_da_cabeça = cabeça.xcor()
        y_da_cabeça = cabeça.ycor()
        segmentos[0].goto(x_da_cabeça, y_da_cabeça)

    # Finalmente, move a cabeça para o próximo passo
    mover()

    # Controla a velocidade do jogo (um pequeno delay para não rodar na velocidade da luz)
    import time

    time.sleep(0.1)