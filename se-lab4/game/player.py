import math
import pygame


class Puller:
    """Represents a puller character anchor on either side of the rope."""

    def __init__(self, x, y, color, label):
        self.x = x
        self.y = y
        self.color = color
        self.label = label
        self.font = pygame.font.SysFont(None, 24)

    def render(self, surface, lean=0.0):
        """Draw avatar with a leaning animation based on pulling momentum."""

        # Limit the lean so the character remains visually stable.
        lean = max(-15.0, min(15.0, lean))

        # Body
        body_surface = pygame.Surface((40, 70), pygame.SRCALPHA)
        pygame.draw.rect(
            body_surface,
            self.color,
            pygame.Rect(0, 0, 40, 70),
            border_radius=6
        )

        rotated_body = pygame.transform.rotate(body_surface, lean)
        body_rect = rotated_body.get_rect(
            center=(self.x, self.y)
        )
        surface.blit(rotated_body, body_rect)

        # Head
        head_surface = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.circle(
            head_surface,
            (240, 210, 180),
            (20, 20),
            16
        )

        rotated_head = pygame.transform.rotate(head_surface, lean)
        head_rect = rotated_head.get_rect(
            center=(self.x, self.y - 50)
        )
        surface.blit(rotated_head, head_rect)

        # Name / control tag
        label_surf = self.font.render(
            self.label,
            True,
            (240, 240, 240)
        )
        surface.blit(
            label_surf,
            (
                self.x - label_surf.get_width() // 2,
                self.y + 45
            )
        )