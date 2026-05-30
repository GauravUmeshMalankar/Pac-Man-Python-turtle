

import winsound
import turtle
import random
from Constant import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE, ENEMY_NUMBER
from renderer import Wall, Pellet, PowerPellet, UiPen
from actors import Player, Enemy

def init_screen() -> turtle._Screen:
    
    screen = turtle.Screen()
    screen.tracer(0)
    screen.title("Pac-Man")
    screen.setup(SCREEN_WIDTH + 10, SCREEN_HEIGHT + 10)
    screen.bgcolor("black")
    return screen

def bind_controls(screen, player):
    "Keyboard & mouse bindings"

    screen.listen()
    screen.onkeypress(player.turn_right, "Right")
    screen.onkeypress(player.turn_left, "Left")
    screen.onkeypress(player.turn_up, "Up")
    screen.onkeypress(player.turn_down, "Down")

def game_loop(screen, player, score_pen, lives_pen, pellet_pen, power_pen, player_start_x, player_start_y, enemies) -> None:
    
    # Score, lives and game messages
    score_pen.write_score(player.score, player.lives, pellet_pen.stamps, power_pen.stamps)
    lives_pen.write_lives(player.lives, pellet_pen.stamps, power_pen.stamps)

    for(px, py), stamp_id in list (pellet_pen.stamps.items()):
        if player.distance(px, py) < CELL_SIZE / 2 and (px, py) != (player_start_x, player_start_y):
            winsound.PlaySound("eat.wav", winsound.SND_ASYNC)
        
            pellet_pen.clearstamp(stamp_id)
            del pellet_pen.stamps[(px, py)]
            player.score += 2
        # Skip points on game start from first pellet
        elif player.distance(px, py) < CELL_SIZE / 2 and (px, py) == (player_start_x, player_start_y):
            pellet_pen.clearstamp(stamp_id)
            del pellet_pen.stamps[(px, py)]

    # Collision for player power pellet
    for (px, py), stamp_id in list(power_pen.stamps.items()):
        if player.distance(px, py) < CELL_SIZE / 2:
            winsound.PlaySound("eat.wav", winsound.SND_ASYNC)
            
            power_pen.clearstamp(stamp_id)
            del power_pen.stamps[(px, py)]
            player.score += 50
            # Speed Boost for player
            player.move_speed += 7
            screen.ontimer(player.reset_speed, 3000)


    player.move()
    player.check_wall_collision()

    # Update Enemies
    for enemy in enemies:
        enemy.move()
        enemy.check_wall_collision()
        enemy.go_after_player()

        if enemy.distance(player) < CELL_SIZE / 2:
            winsound.PlaySound("death.wav", winsound.SND_ASYNC)
           
            # Ensures player does not spawn near enemy
            safe_spots = []
            for pellet in pellet_pen.pellets:
                if all(enemy.distance(pellet) > CELL_SIZE * 5 for enemy in enemies):
                    safe_spots.append(pellet)

            player.goto(random.choice(safe_spots))
            player.lives  -= 1
    # Win game
    if len(power_pen.stamps) == 0 and len(pellet_pen.stamps) == 0:
        player.state = "stop"
        for enemy in enemies:
            enemy.hideturtle()
            enemy.state = "stop"
            #screen.ontimer(screen.bye, 3000)
            enemy.hideturtle()

        win_pen = turtle.Turtle()
        win_pen.hideturtle()
        win_pen.color("yellow")
        win_pen.penup()
        win_pen.goto(0, 0)

        win_pen.write(
            "YOU WIN!\nPress ENTER to Restart",
            align="center",
            font=("Arial", 24, "bold")
        )

        screen.listen()
        screen.onkeypress(lambda: restart_game(screen), "Return")

        return
    
    # Game over
    if player.lives == 0:
        player.state = "stop"
        player.hideturtle()
        for enemy in enemies:
            enemy.state = "stop"
            #screen.ontimer(screen.bye, 3000)
            enemy.hideturtle()

        # Show Game Over text
        game_over_pen = turtle.Turtle()
        game_over_pen.hideturtle()
        game_over_pen.color("white")
        game_over_pen.penup()
        game_over_pen.goto(0, 0)

        game_over_pen.write(
            "GAME OVER\nPress ENTER to Restart",
            align="center",
            font=("Arial", 24, "bold")
        )

        # Restart game on Enter key
        screen.listen()
        screen.onkeypress(lambda: restart_game(screen), "Return")

        return
    
 
    screen.update()
    
    screen.ontimer(lambda: game_loop(screen, player, score_pen, 
                                     lives_pen, pellet_pen, power_pen, 
                                     player_start_x, player_start_y, 
                                     enemies ), 1000 // 60)
    
def restart_game(screen):
    turtle.clearscreen()
    main()






def main() -> None:
    screen = init_screen()
    screen.register_shape("pac.gif")
    screen.register_shape("up.gif")
    screen.register_shape("down.gif")
    screen.register_shape("left.gif")
    screen.register_shape("right.gif")
    screen.register_shape("green_enemy.gif")
    screen.register_shape("pink_enemy.gif")
    screen.register_shape("red_enemy.gif")
    screen.register_shape("wall.gif")
   

    wall_pen = Wall()
    pellet_pen = Pellet()
    power_pen = PowerPellet()
    ui_pen = UiPen()
    score_pen = UiPen()
    lives_pen = UiPen()
    
    wall_pen.draw()
    walls = wall_pen.walls
    pellet_pen.draw()
    pellets = pellet_pen.pellets
    power_pen.draw()
    ui_pen.draw_ui_area()

    player_start_coor = random.choice(pellet_pen.pellets)
    player_start_x = player_start_coor[0]
    player_start_y = player_start_coor[1]

    player = Player(walls)
    player.goto(player_start_x, player_start_y)

    # Create Enemies
    enemy_colors = ["green_enemy.gif", "pink_enemy.gif", "red_enemy.gif"]
    enemies = []

    for _ in range(ENEMY_NUMBER):
        safe_spots = []
        for pellet in pellets:
            if player.distance(pellet) > CELL_SIZE * 5:
                safe_spots.append(pellet)

        enemy_start_x, enemy_start_y = random.choice(safe_spots)
        enemy = Enemy(enemy_start_x, enemy_start_y, walls, player)
        enemy.shape(random.choice(enemy_colors))
      
        enemies.append(enemy)
    
    # Start of the game settings
    winsound.PlaySound("start_up.wav", winsound.SND_ASYNC)
   
    screen.ontimer(lambda:bind_controls(screen, player), 2500)
    for enemy in enemies:
        screen.ontimer(enemy.start_move, 2500)
    
    game_loop(screen, player, score_pen, lives_pen, 
              pellet_pen, power_pen, player_start_x, 
              player_start_y, enemies)
    
    screen.mainloop()

if __name__ == "__main__":
    main()
