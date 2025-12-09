
import pygame,sys

class MusicHandler:
    pass

def main():
    pygame.init()
    screen = pygame.display.set_mode((500, 700))
    pygame.display.set_caption("Kawaii MP3 for the gurls! :3 ")

    main_image = pygame.image.load("girlymp3 main interface.png")
    play = pygame.image.load("play button.png")
    plays = pygame.transform.scale_by(play, 0.5)
    pause = pygame.image.load("pause button.png")
    pauses = pygame.transform.scale_by(pause, 0.5)
    replay = pygame.image.load("replay icon.png")
    replays = pygame.transform.scale_by(replay, 0.5)
    skipforward = pygame.image.load("skip forward icon.png")
    skipforwards = pygame.transform.scale_by(skipforward, 0.5)
    skipbackward = pygame.image.load("skip backward button.png")
    skipbackwards = pygame.transform.scale_by(skipbackward, 0.5)

    playrect = plays.get_rect()
    pauserect = pauses.get_rect()
    replayrect = replays.get_rect()
    skipforrect = skipforwards.get_rect()
    skipbackrect = skipbackwards.get_rect()

    playrect.center = (249, 625)
    pauserect.center = (249,625)
    replayrect.center = (50,625)
    skipbackrect.center=(150,625)
    skipforrect.center=(350,625)




    screen.blit(main_image, (0,0))
    screen.blit(plays, playrect)
    screen.blit(replays, replayrect)
    screen.blit(skipbackwards, skipbackrect)
    screen.blit(skipforwards, skipforrect)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


        pygame.display.update()





if __name__ == '__main__':
    main()

