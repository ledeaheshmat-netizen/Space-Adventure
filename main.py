import pygame
import random
from entities import Player, FallingObject, WIDTH, HEIGHT


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Space Adventure')
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    stars = [(random.randrange(WIDTH), random.randrange(HEIGHT)) for _ in range(90)]
    spawn = pygame.USEREVENT + 1
    pygame.time.set_timer(spawn, 650)
    player = Player()
    objects = []
    score, lives = 0, 3
    state = 'playing'
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == spawn and state == 'playing':
                objects.append(FallingObject(random.choice(['star', 'star', 'rock'])))
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and state != 'playing':
                player = Player()
                objects.clear()
                score, lives = 0, 3
                state = 'playing'
        if state == 'playing':
            player.update(pygame.key.get_pressed())
            for obj in objects[:]:
                obj.update()
                if player.rect.colliderect(obj.rect):
                    objects.remove(obj)
                    if obj.kind == 'star':
                        score += 1
                    else:
                        lives -= 1
                    if lives <= 0:
                        state = 'You lose!'
                        break
                    if score >= 10:
                        state = 'You win!'
                        break
                elif obj.rect.top > HEIGHT:
                    objects.remove(obj)
        screen.fill((12, 18, 40))
        for point in stars:
            pygame.draw.circle(screen, (120, 130, 160), point, 1)
        player.draw(screen)
        for obj in objects:
            obj.draw(screen)
        screen.blit(font.render(f'Score: {score}/10   Lives: {lives}', True, (255,255,255)), (15,15))
        if state != 'playing':
            pygame.draw.rect(screen, (25,35,65), (65,280,470,130))
            for i, line in enumerate([state, 'Press SPACE to restart']):
                label = font.render(line, True, (255,255,255))
                screen.blit(label, label.get_rect(center=(WIDTH//2, 315+i*45)))
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()

if __name__ == '__main__':
    main()
