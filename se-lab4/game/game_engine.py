import random
import pygame
from game.rope import Rope
from game.player import Puller


class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.rope = Rope(width, height)

        self.player = Puller(
            90,
            height // 2,
            (50, 120, 220),
            "PLAYER (A/D)"
        )

        self.computer = Puller(
            width - 90,
            height // 2,
            (220, 80, 50),
            "COMPUTER"
        )

        self.last_key = None
        self.winner = None
        self.game_state = "PLAYING"

        # Computer difficulty
        self.computer_pull_cooldown = 190
        self.last_computer_pull = pygame.time.get_ticks()

        # 45-second match timer
        self.match_duration = 45000
        self.match_start_time = pygame.time.get_ticks()

        # Sudden Death
        self.sudden_death = False

        self.font_big = pygame.font.SysFont(None, 48)
        self.font_small = pygame.font.SysFont(None, 26)

    def handle_event(self, event):

        # R resets the game at any time.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            self.reset()
            return

        if self.game_state != "PLAYING":
            return

        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_a, pygame.K_d):

                # A and D must alternate.
                if event.key != self.last_key:

                    # Normal pull.
                    # Sudden Death = double pull.
                    pull_strength = (
                        2.0 if self.sudden_death else 1.0
                    )

                    self.rope.pull_left(pull_strength)

                    self.last_key = event.key

    def update(self):

        if self.game_state != "PLAYING":
            return

        now = pygame.time.get_ticks()

        # -------------------------------------------------
        # 45-SECOND TIMER
        # -------------------------------------------------

        elapsed_time = now - self.match_start_time

        if elapsed_time >= self.match_duration:
            self.sudden_death = True

        # -------------------------------------------------
        # DYNAMIC COMPUTER DIFFICULTY
        # -------------------------------------------------

        distance_to_left_goal = (
            self.rope.marker_x - self.rope.left_win_x
        )

        total_distance = (
            self.rope.right_win_x - self.rope.left_win_x
        )

        danger = 1.0 - (
            distance_to_left_goal / total_distance
        )

        danger = max(0.0, min(1.0, danger))

        # Computer gets more aggressive when
        # player approaches the winning boundary.
        if danger > 0.5:
            cooldown = max(
                100,
                int(190 - danger * 75)
            )
        else:
            cooldown = 190

        if now - self.last_computer_pull >= cooldown:

            # Moderate computer strength.
            computer_strength = random.uniform(
                0.7,
                1.1
            )

            # Moderate difficulty surge.
            if danger > 0.5:
                computer_strength *= (
                    1.0 + danger * 0.45
                )

            # Sudden Death doubles computer pull.
            if self.sudden_death:
                computer_strength *= 2.0

            self.rope.pull_right(computer_strength)

            self.last_computer_pull = now

        # -------------------------------------------------
        # WINNER CHECK
        # -------------------------------------------------

        result = self.rope.check_winner()

        if result:
            self.winner = result
            self.game_state = "GAME_OVER"

    def reset(self):

        self.rope.reset()

        self.last_key = None
        self.winner = None
        self.game_state = "PLAYING"

        current_time = pygame.time.get_ticks()

        self.last_computer_pull = current_time
        self.match_start_time = current_time

        self.sudden_death = False

    def render(self, screen):

        screen.fill((30, 32, 36))

        # Mud area
        mud_rect = pygame.Rect(
            self.width // 2 - 120,
            self.height // 2 - 80,
            240,
            160
        )

        pygame.draw.rect(
            screen,
            (45, 38, 30),
            mud_rect,
            border_radius=12
        )

        # Rope
        self.rope.render(screen)

        # Pullers
        self.player.render(
            screen,
            lean=-8.0
        )

        self.computer.render(
            screen,
            lean=8.0
        )

        # -------------------------------------------------
        # TIMER
        # -------------------------------------------------

        if self.sudden_death:

            timer_text = "SUDDEN DEATH!"

        else:

            elapsed_time = (
                pygame.time.get_ticks()
                - self.match_start_time
            )

            remaining_seconds = max(
                0,
                (self.match_duration - elapsed_time) // 1000
            )

            timer_text = f"Time: {remaining_seconds}s"

        timer_surf = self.font_small.render(
            timer_text,
            True,
            (240, 220, 80)
        )

        screen.blit(
            timer_surf,
            (
                self.width // 2
                - timer_surf.get_width() // 2,
                75
            )
        )

        # Instructions
        inst_surf = self.font_small.render(
            "Alternate [A] and [D] keys rapidly to pull!",
            True,
            (210, 210, 210)
        )

        screen.blit(
            inst_surf,
            (
                self.width // 2
                - inst_surf.get_width() // 2,
                40
            )
        )

        # -------------------------------------------------
        # GAME OVER
        # -------------------------------------------------

        if self.game_state == "GAME_OVER":

            overlay = pygame.Surface(
                (self.width, self.height),
                pygame.SRCALPHA
            )

            overlay.fill(
                (0, 0, 0, 180)
            )

            screen.blit(
                overlay,
                (0, 0)
            )

            win_text = f"{self.winner} WINS!"

            color = (
                (80, 220, 80)
                if self.winner == "PLAYER"
                else (240, 80, 80)
            )

            text_surf = self.font_big.render(
                win_text,
                True,
                color
            )

            screen.blit(
                text_surf,
                (
                    self.width // 2
                    - text_surf.get_width() // 2,
                    self.height // 2 - 50
                )
            )

            restart_surf = self.font_small.render(
                "Press [R] to Play Again",
                True,
                (240, 240, 240)
            )

            screen.blit(
                restart_surf,
                (
                    self.width // 2
                    - restart_surf.get_width() // 2,
                    self.height // 2 + 10
                )
            )