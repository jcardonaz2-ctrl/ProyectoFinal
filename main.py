import pygame
from pygame.math import Vector2
import random

pygame.init()

# Dimensiones de la ventana
ANCHO = 720
ALTO = 480

# Colores
VERDE_CLARO = (175, 215, 70)
VERDE_OSCURO = (100, 160, 50)
ROJO = (200, 0, 0)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Inicialización de ventana
WIN = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake Game - Sin imágenes")
SCORE_TEXT = pygame.font.SysFont("Russo One", 20)


class Snake:
    def __init__(self):
        self.body = [Vector2(100, 100), Vector2(80, 100), Vector2(60, 100)]
        self.direction = Vector2(20, 0)
        self.add = False

    def draw(self):
        for bloque in self.body:
            pygame.draw.rect(WIN, VERDE_OSCURO, pygame.Rect(bloque.x, bloque.y, 20, 20))
        # cabeza un poco más brillante
        pygame.draw.rect(WIN, (0, 255, 0), pygame.Rect(self.body[0].x, self.body[0].y, 20, 20))

    def move(self):
        if self.add:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy
            self.add = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy

    def move_up(self):
        if self.direction.y != 20:
            self.direction = Vector2(0, -20)

    def move_down(self):
        if self.direction.y != -20:
            self.direction = Vector2(0, 20)

    def move_right(self):
        if self.direction.x != -20:
            self.direction = Vector2(20, 0)

    def move_left(self):
        if self.direction.x != 20:
            self.direction = Vector2(-20, 0)

    def die(self):
        # fuera de límites
        if self.body[0].x < 0 or self.body[0].x >= ANCHO or self.body[0].y < 0 or self.body[0].y >= ALTO:
            return True
        # se toca a sí misma
        for bloque in self.body[1:]:
            if self.body[0] == bloque:
                return True
        return False


class Apple:
    def __init__(self):
        self.generate()

    def draw(self):
        pygame.draw.circle(WIN, ROJO, (int(self.pos.x) + 10, int(self.pos.y) + 10), 10)

    def generate(self):
        self.x = random.randrange(0, ANCHO // 20)
        self.y = random.randrange(0, ALTO // 20)
        self.pos = Vector2(self.x * 20, self.y * 20)

    def check_collision(self, snake):
        if snake.body[0] == self.pos:
            self.generate()
            snake.add = True
            return True
        return False


def game_over(score):
    font_big = pygame.font.SysFont("Russo One", 40)
    font_small = pygame.font.SysFont("Russo One", 20)
    while True:
        WIN.fill(NEGRO)
        msg = font_big.render(f"GAME OVER - SCORE: {score}", True, (255, 0, 0))
        restart_msg = font_small.render("Presiona R para reiniciar o ESC para salir", True, BLANCO)
        WIN.blit(msg, ((ANCHO - msg.get_width()) // 2, ALTO // 2 - 40))
        WIN.blit(restart_msg, ((ANCHO - restart_msg.get_width()) // 2, ALTO // 2 + 20))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                    return False
                elif event.key == pygame.K_ESCAPE:
                    return False


def main():
    snake = Snake()
    apple = Apple()
    score = 0
    fps = pygame.time.Clock()
    running = True

    while running:
        fps.tick(10)  # velocidad
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.move_up()
                elif event.key == pygame.K_DOWN:
                    snake.move_down()
                elif event.key == pygame.K_RIGHT:
                    snake.move_right()
                elif event.key == pygame.K_LEFT:
                    snake.move_left()

        snake.move()
        if apple.check_collision(snake):
            score += 1

        if snake.die():
            running = game_over(score)

        WIN.fill(VERDE_CLARO)
        snake.draw()
        apple.draw()

        text = SCORE_TEXT.render(f"Score: {score}", True, BLANCO)
        WIN.blit(text, (ANCHO - text.get_width() - 20, 20))

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()

