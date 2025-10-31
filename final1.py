import pygame
import sys
import random

pygame.init()

class TicTacToe:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Tic Tac Toe")
        
        # === Load Images ===
        try:
            self.background = pygame.image.load("image1.png").convert()
            self.background = pygame.transform.scale(self.background, (self.width, self.height))
            self.has_background = True
            print("Image de fond chargée avec succès.")
        except Exception as e:
            print(f"Impossible de charger image1.png : {e}")
            self.has_background = False
        
        try:
            self.img_x = pygame.image.load("Kitty.png").convert_alpha()
            self.img_x = pygame.transform.scale(self.img_x, (180, 180))
            self.has_x_image = True
            print("Image X chargée avec succès.")
        except Exception as e:
            print(f"Impossible de charger Kitty.png : {e}")
            self.has_x_image = False
        
        try:
            self.img_o = pygame.image.load("Kuromi.png").convert_alpha()
            self.img_o = pygame.transform.scale(self.img_o, (180, 180))
            self.has_o_image = True
            print("Image O chargée avec succès.")
        except Exception as e:
            print(f"Impossible de charger Kuromi.png : {e}")
            self.has_o_image = False

        # === Colors ===
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.ROSE = (255, 182, 193)  # Fond rose
        self.LINE_WIDTH = 5
        
        # === Game Data ===
        self.grille = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
        self.difficulte = None
        self.game_state = "menu"  # can be: menu, playing, game_over
        self.winner = None
        
        # === Fonts ===
        self.font = pygame.font.SysFont("Zombie", 74)
        self.small_font = pygame.font.SysFont("Zombie", 36)
        
    def reinitialiser_grille(self):
        self.grille = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
        self.winner = None
        
    def draw_grid(self):
        pygame.draw.line(self.screen, self.BLACK, (200, 0), (200, 600), self.LINE_WIDTH)
        pygame.draw.line(self.screen, self.BLACK, (400, 0), (400, 600), self.LINE_WIDTH)
        pygame.draw.line(self.screen, self.BLACK, (0, 200), (600, 200), self.LINE_WIDTH)
        pygame.draw.line(self.screen, self.BLACK, (0, 400), (600, 400), self.LINE_WIDTH)
    
    def draw_symbols(self):
        for i in range(3):
            for j in range(3):
                x = j * 200 + 10
                y = i * 200 + 10
                
                if self.grille[i][j] == "O":
                    if self.has_o_image:
                        self.screen.blit(self.img_o, (x, y))
                    else:
                        pygame.draw.circle(self.screen, self.BLACK, (x + 90, y + 90), 60, 5)
                        
                elif self.grille[i][j] == "X":
                    if self.has_x_image:
                        self.screen.blit(self.img_x, (x, y))
                    else:
                        center_x = x + 90
                        center_y = y + 90
                        pygame.draw.line(self.screen, self.BLACK, (center_x - 50, center_y - 50), (center_x + 50, center_y + 50), 5)
                        pygame.draw.line(self.screen, self.BLACK, (center_x + 50, center_y - 50), (center_x - 50, center_y + 50), 5)
    
    def draw_menu(self):
        if self.has_background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(self.ROSE)
        
        overlay = pygame.Surface((500, 400))
        overlay.set_alpha(200)
        overlay.fill(self.WHITE)
        self.screen.blit(overlay, (50, 100))
        
        title = self.font.render("TIC TAC TOE", True, self.BLACK)
        self.screen.blit(title, title.get_rect(center=(300, 150)))
        
        easy = self.small_font.render("1. Mode FACILE", True, self.BLACK)
        self.screen.blit(easy, easy.get_rect(center=(300, 270)))
        
        hard = self.small_font.render("2. Mode DIFFICILE", True, self.BLACK)
        self.screen.blit(hard, hard.get_rect(center=(300, 350)))
        
        instruction = self.small_font.render("Appuie sur 1 ou 2", True, self.BLACK)
        self.screen.blit(instruction, instruction.get_rect(center=(300, 450)))
    
    def draw_game_over(self, message):
        overlay = pygame.Surface((600, 600))
        overlay.set_alpha(200)
        overlay.fill(self.WHITE)
        self.screen.blit(overlay, (0, 0))
        
        text = self.font.render(message, True, self.BLACK)
        self.screen.blit(text, text.get_rect(center=(300, 250)))
        
        restart = self.small_font.render("Appuie sur R pour rejouer", True, self.BLACK)
        self.screen.blit(restart, restart.get_rect(center=(300, 350)))
        
        menu = self.small_font.render("Appuie sur M pour le menu", True, self.BLACK)
        self.screen.blit(menu, menu.get_rect(center=(300, 400)))
    
    def get_cell_from_mouse(self, pos):
        x, y = pos
        col = x // 200
        row = y // 200
        return row, col
    
    def win_conditions(self, symbole):
        for i in range(3):
            if self.grille[i][0] == self.grille[i][1] == self.grille[i][2] == symbole:
                return True
        for j in range(3):
            if self.grille[0][j] == self.grille[1][j] == self.grille[2][j] == symbole:
                return True
        if self.grille[0][0] == self.grille[1][1] == self.grille[2][2] == symbole:
            return True
        if self.grille[0][2] == self.grille[1][1] == self.grille[2][0] == symbole:
            return True
        return False
    
    def grille_pleine(self):
        return all(" " not in ligne for ligne in self.grille)
    
    def coup_aleatoire(self):
        libres = [(i, j) for i in range(3) for j in range(3) if self.grille[i][j] == " "]
        if libres:
            i, j = random.choice(libres)
            self.grille[i][j] = "X"
    
    def coup_intelligent(self):
        # Gagner si possible
        for i in range(3):
            for j in range(3):
                if self.grille[i][j] == " ":
                    self.grille[i][j] = "X"
                    if self.win_conditions("X"):
                        return
                    self.grille[i][j] = " "
        # Bloquer le joueur
        for i in range(3):
            for j in range(3):
                if self.grille[i][j] == " ":
                    self.grille[i][j] = "O"
                    if self.win_conditions("O"):
                        self.grille[i][j] = "X"
                        return
                    self.grille[i][j] = " "
        # Sinon, coup aléatoire
        self.coup_aleatoire()
    
    def coup_ordinateur(self):
        if self.difficulte == "facile":
            self.coup_aleatoire()
        else:
            self.coup_intelligent()
    
    def run(self):
        running = True
        clock = pygame.time.Clock()
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if self.game_state == "menu":
                        if event.key == pygame.K_1:
                            self.difficulte = "facile"
                            self.game_state = "playing"
                            self.reinitialiser_grille()
                        elif event.key == pygame.K_2:
                            self.difficulte = "difficile"
                            self.game_state = "playing"
                            self.reinitialiser_grille()
                    
                    elif self.game_state == "game_over":
                        if event.key == pygame.K_r:
                            self.reinitialiser_grille()
                            self.game_state = "playing"
                        elif event.key == pygame.K_m:
                            self.game_state = "menu"
                            self.reinitialiser_grille()
                
                if event.type == pygame.MOUSEBUTTONDOWN and self.game_state == "playing":
                    pos = pygame.mouse.get_pos()
                    row, col = self.get_cell_from_mouse(pos)
                    if 0 <= row < 3 and 0 <= col < 3 and self.grille[row][col] == " ":
                        self.grille[row][col] = "O"
                        if self.win_conditions("O"):
                            self.winner = "Joueur"
                            self.game_state = "game_over"
                            if self.difficulte == "facile":
                                print("Bravo ! Passage en mode difficile...")
                                pygame.time.wait(1000)
                                self.difficulte = "difficile"
                                self.reinitialiser_grille()
                                self.game_state = "playing"
                        elif self.grille_pleine():
                            self.winner = "Nul"
                            self.game_state = "game_over"
                        else:
                            pygame.time.wait(500)
                            self.coup_ordinateur()
                            if self.win_conditions("X"):
                                self.winner = "Ordinateur"
                                self.game_state = "game_over"
                            elif self.grille_pleine():
                                self.winner = "Nul"
                                self.game_state = "game_over"
        
            # === DISPLAY ===
            if self.game_state == "menu":
                self.draw_menu()
            
            elif self.game_state == "playing":
                self.screen.fill(self.ROSE)
                self.draw_grid()
                self.draw_symbols()
                
                diff_text = self.small_font.render(f"Mode: {self.difficulte.upper()}", True, self.BLACK)
                bg = pygame.Surface((300, 40))
                bg.set_alpha(180)
                bg.fill(self.WHITE)
                self.screen.blit(bg, (5, 5))
                self.screen.blit(diff_text, (10, 10))
            
            elif self.game_state == "game_over":
                self.screen.fill(self.ROSE)
                self.draw_grid()
                self.draw_symbols()
                if self.winner == "Joueur":
                    self.draw_game_over("Tu as gagné !")
                elif self.winner == "Ordinateur":
                    self.draw_game_over("Tu as perdu !")
                else:
                    self.draw_game_over("Match nul !")
            
            pygame.display.flip()
            clock.tick(60)
        
        pygame.quit()
        sys.exit()


# === Launch the game ===
if __name__ == "__main__":
    game = TicTacToe(600, 600)
    game.run()

