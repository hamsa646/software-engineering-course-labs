import math
import pygame


class Rope:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.center_y = screen_height // 2
        self.marker_x = screen_width // 2

        self.left_win_x = 180
        self.right_win_x = screen_width - 180
        self.pull_step = 12

        self.velocity = 0.0

    def pull_left(self, strength=1.0):
        self.marker_x -= int(self.pull_step * strength)
        self.velocity = -strength

    def pull_right(self, strength=1.0):
        self.marker_x += int(self.pull_step * strength)
        self.velocity = strength

    def check_winner(self):
        if self.marker_x <= self.left_win_x:
            return "PLAYER"
        if self.marker_x >= self.right_win_x:
            return "COMPUTER"
        return None

    def reset(self):
        self.marker_x = float(self.screen_width // 2)
        self.velocity = 0.0

    def render(self, surface):
        # Higher movement means higher visible rope tension.
        tension = min(1.0, abs(self.velocity))

        # Draw the rope as connected segments with slight waviness.
        start_x = 60
        end_x = self.screen_width - 60
        segments = 24
        segment_width = (end_x - start_x) / segments

        points = []

        for i in range(segments + 1):
            x = start_x + i * segment_width

            # Waviness is stronger when tension is higher.
            wave = math.sin(i * 0.9 + pygame.time.get_ticks() * 0.015)
            amplitude = 2.0 + tension * 5.0

            y = self.center_y + wave * amplitude
            points.append((int(x), int(y)))

        pygame.draw.lines(
            surface,
            (180, 140, 90),
            False,
            points,
            10
        )

        # Goal markers
        pygame.draw.line(
            surface,
            (50, 200, 50),
            (self.left_win_x, self.center_y - 40),
            (self.left_win_x, self.center_y + 40),
            4
        )

        pygame.draw.line(
            surface,
            (200, 50, 50),
            (self.right_win_x, self.center_y - 40),
            (self.right_win_x, self.center_y + 40),
            4
        )

        # Center boundary
        pygame.draw.line(
            surface,
            (120, 120, 120),
            (self.screen_width // 2, self.center_y - 20),
            (self.screen_width // 2, self.center_y + 20),
            2
        )

        # Flag
        flag_rect = pygame.Rect(
            int(self.marker_x) - 12,
            self.center_y - 24,
            24,
            48
        )

        pygame.draw.rect(
            surface,
            (230, 40, 40),
            flag_rect,
            border_radius=4
        )

        pygame.draw.rect(
            surface,
            (255, 255, 255),
            flag_rect,
            width=2,
            border_radius=4
        )