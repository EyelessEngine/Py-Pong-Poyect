import pygame
import sys
import random

# Inicializar pygame
pygame.init()

# Configuración de la pantalla
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong - Mejorado")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Variables del juego
FPS = 60
clock = pygame.time.Clock()

# Paletas
PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
paddle_speed = 7

# Paleta izquierda (jugador 1)
paddle1 = pygame.Rect(10, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)

# Paleta derecha (jugador 2 - AI)
paddle2 = pygame.Rect(WIDTH - 20, HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)

# Bola
BALL_SIZE = 15
ball = pygame.Rect(WIDTH // 2 - BALL_SIZE // 2, HEIGHT // 2 - BALL_SIZE // 2, BALL_SIZE, BALL_SIZE)

ball_speed_x = 5
ball_speed_y = 5

# Puntuaciones
score1 = 0
score2 = 0
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 24)

# Variables para AI
ai_difficulty = 0.8  # 0.0 = fácil, 1.0 = difícil

# Variable de pausa
paused = False

def draw():
    screen.fill(BLACK)
    
    # Dibujar paletas con colores diferentes
    pygame.draw.rect(screen, BLUE, paddle1)
    pygame.draw.rect(screen, RED, paddle2)
    
    # Dibujar bola
    pygame.draw.ellipse(screen, WHITE, ball)
    
    # Línea central punteada
    for y in range(0, HEIGHT, 30):
        pygame.draw.line(screen, GRAY, (WIDTH // 2, y), (WIDTH // 2, y + 10), 2)
    
    # Puntuación
    score_text = font.render(f"{score1} : {score2}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))
    
    # Instrucciones
    instructions = small_font.render("W/S para mover, P para pausar, ESC para salir", True, GRAY)
    screen.blit(instructions, (10, HEIGHT - 30))
    
    # Pantalla de pausa
    if paused:
        # Overlay semi-transparente
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # Texto de pausa
        pause_text = font.render("PAUSA", True, YELLOW)
        pause_rect = pause_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
        screen.blit(pause_text, pause_rect)
        
        # Instrucciones de pausa
        resume_text = small_font.render("Presiona P para continuar", True, WHITE)
        resume_rect = resume_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
        screen.blit(resume_text, resume_rect)
    
    pygame.display.flip()

def ball_restart():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH // 2, HEIGHT // 2)
    # Dirección aleatoria al reiniciar
    ball_speed_x = random.choice([-5, 5])
    ball_speed_y = random.choice([-5, 5])

def ai_move():
    """IA simple para el jugador 2"""
    if ball_speed_x > 0:  # Solo mover si la bola viene hacia la IA
        # Predicción de dónde estará la bola
        predicted_y = ball.y + (ball_speed_y * (WIDTH - ball.x) / ball_speed_x)
        
        # Mover la paleta hacia la bola predicha
        if predicted_y > paddle2.centery + 10 and paddle2.bottom < HEIGHT:
            paddle2.y += paddle_speed * ai_difficulty
        elif predicted_y < paddle2.centery - 10 and paddle2.top > 0:
            paddle2.y -= paddle_speed * ai_difficulty

def handle_collisions():
    global ball_speed_x, ball_speed_y
    
    # Colisiones con paredes superior e inferior
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1
    
    # Colisiones con paletas (mejoradas)
    if ball.colliderect(paddle1) and ball_speed_x < 0:
        ball_speed_x *= -1
        # Añadir efecto de ángulo basado en dónde golpea la paleta
        relative_intersect_y = (paddle1.centery - ball.centery) / (PADDLE_HEIGHT / 2)
        ball_speed_y = -relative_intersect_y * 7
    
    if ball.colliderect(paddle2) and ball_speed_x > 0:
        ball_speed_x *= -1
        # Añadir efecto de ángulo basado en dónde golpea la paleta
        relative_intersect_y = (paddle2.centery - ball.centery) / (PADDLE_HEIGHT / 2)
        ball_speed_y = -relative_intersect_y * 7

def main():
    global score1, score2, paused
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_p:
                    # Alternar pausa
                    paused = not paused

        # Solo actualizar el juego si no está pausado
        if not paused:
            # Movimiento paleta jugador 1
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w] and paddle1.top > 0:
                paddle1.y -= paddle_speed
            if keys[pygame.K_s] and paddle1.bottom < HEIGHT:
                paddle1.y += paddle_speed

            # IA para jugador 2
            ai_move()

            # Movimiento bola
            ball.x += ball_speed_x
            ball.y += ball_speed_y

            # Manejar colisiones
            handle_collisions()

            # Puntuación
            if ball.left <= 0:
                score2 += 1
                ball_restart()
            elif ball.right >= WIDTH:
                score1 += 1
                ball_restart()

        draw()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
