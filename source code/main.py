#spaghetti a la andy
import pygame
import utils
import asyncio
pygame.init()
pygame.font.init()
font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 50)
small_font = pygame.font.SysFont("Arial", 15)

async def main():
    screen_width = 800
    screen_height = 600
    screen = pygame.display.set_mode((screen_width, screen_height))

    #colours
    black = (0,0,0)
    gray = (100,100,100)
    white = (255,255,255)
    red = (255,0,0)
    green = (0,255,0)
    blue = (0,0,255)
    orange = (255,165,0)
    cyan = (0,255,255)
    dark_gray = (50,50,50)


    #gamestate variables
    card_counter = 0
    player_card_x = 100
    dealercard_x = 100
    playing = True
    dealing = True
    actionselect = 1
    resetbuffer = True

    lose = False
    win= False
    standing = False

    spacejustpressed = False
    prevframespacepressed = False
    spacebarkeydown = False
    gameover = False

    dealerfinished = False
    #buttons and stuff
    fight_key = big_font.render("HIT LIKE A MAN", True, red)
    fight_rect = fight_key.get_rect()
    fight_rect.center = (200,500)
    mercy_key = small_font.render("stand like a chump", True, gray)
    mercy_rect = mercy_key.get_rect()
    mercy_rect.center = (600,500)

    win_key = big_font.render("YOU WIN! GAMBLE MORE!", True, red)
    win_rect = win_key.get_rect()
    win_rect.center = (400,500)
    lose_key = font.render("you lose. GAMBLE MORE!!!!", True, red)
    lose_rect = lose_key.get_rect()
    lose_rect.center = (400,500)


    #game loop
    run = True
    while run == True:

        screen.fill(black)

        # setup code
        dealer = utils.scorecards(utils.dealercards)
        player = utils.scorecards(utils.mycards)
        keys = pygame.key.get_pressed()

        # dealing cards
        if dealing == True:
            utils.playerchoosecard()
            utils.playerchoosecard()
            utils.dealerchoosecard()
            utils.dealerchoosecard()
            dealing = False

        if player > 21:
            lose = True
        if dealer > 21:
            win = True


        # dealer playing code
        if playing == False and win == False and lose == False:
            while dealer < 17 and dealer < player:
                dealer = utils.scorecards(utils.dealercards)
                utils.dealerchoosecard()
            if 22 > player > dealer:
                win = True
            if 22 > dealer > player:
                lose = True
            if player == dealer:
                win = True

        # input code
        spacejustpressed = False
        if keys[pygame.K_SPACE] and prevframespacepressed == False:
            spacejustpressed = True
            prevframespacepressed = True
        if prevframespacepressed == True and not keys[pygame.K_SPACE]:
            prevframespacepressed = False

        # printing the win or lose messages
        if win or lose:

            if win:
                pygame.draw.rect(screen, gray, win_rect)
                screen.blit(win_key, win_rect)

            if lose:
                pygame.draw.rect(screen, gray, lose_rect)
                screen.blit(lose_key, lose_rect)


            if spacejustpressed == True:
                utils.mycards = []
                utils.dealercards = []
                utils.cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"] * 4
                card_counter = 0
                player_card_x = 100
                dealercard_x = 100
                playing = True
                dealing = True
                standing = False
                actionselect = 1
                lose = False
                gameover = False
                win = False
                dealerfinished = False
                spacejustpressed = False

        if playing == True and lose == False and win == False :

            # getting left and right inputs
            if keys[pygame.K_LEFT]:
                actionselect = -1
            if keys[pygame.K_RIGHT]:
                actionselect += 1
            if actionselect >= 2:
                actionselect = 2
            if actionselect <= 1:
                actionselect = 1

            # drawing the buttons
            if actionselect == 1:
                pygame.draw.rect(screen, blue, fight_rect)
            if actionselect == 2:
                pygame.draw.rect(screen, dark_gray, mercy_rect)
            screen.blit(fight_key, fight_rect)
            screen.blit(mercy_key, mercy_rect)
            if actionselect == False:
                pass



            #decisions the player makes
            if spacejustpressed == True:
                    #player choice code
                    if actionselect == 1:
                        utils.playerchoosecard()
                        player = utils.scorecards(utils.mycards)
                        if player > 21:
                            lose = True

                    if actionselect == 2:
                        playing = False
                        standing = True
                        gameover = True
                    spacejustpressed = False



        #win/lose error handling
        if win == True and lose == True:
            if dealer > 21 >= player:
                lose = False
            if player > 21 >= dealer:
                win = False
            if dealer <= 21 >= player > dealer:
                lose = False
            if player <= 21 >= dealer > player:
                win = False
            if player == dealer:
                win = True




    #error handling for card overflows
        for i in utils.mycards:
            if card_counter >= 5:
                lose = True
                break
            utils.drawcard(player_card_x, 250, i, screen)
            player_card_x += 100
            card_counter += 1
        card_counter = 0
        player_card_x = 100

        for i in utils.dealercards:
            if card_counter >= 5:
                win = True
                break
            utils.drawcard(dealercard_x, 20, i, screen)
            dealercard_x += 100
            card_counter += 1

        card_counter = 0
        dealercard_x = 100



    #hiding dealer's card
        if playing == True:
            utils.drawcard(dealercard_x, 20, "?", screen)

    #game loop stuff
        pygame.display.update()
        await asyncio.sleep(0)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
    pygame.quit()

asyncio.run(main())

