"""Original vector renderer driven only by immutable game state."""

from __future__ import annotations

from dataclasses import dataclass, field

from .config import GameConfig, load_default_config, load_directions
from .model import AppState, Bomb, Bomber, BodyState, GameState, Helicopter, Parachutist, Projectile


BACKGROUND = (7, 16, 35)
PANEL = (17, 32, 58)
TEXT = (245, 248, 255)
ACCENT = (79, 216, 255)
WARNING = (255, 194, 74)
GROUND = (67, 102, 82)
HOSTILE = (255, 112, 112)


def _px(q: int) -> int:
    return q // 65_536


@dataclass(slots=True)
class Renderer:
    pygame: object
    surface: object
    config: GameConfig | None = None
    _font_hud: object = field(init=False, repr=False)
    _font_prompt: object = field(init=False, repr=False)
    _font_title: object = field(init=False, repr=False)
    _directions: dict[int, tuple[int, int]] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        if self.config is None:
            self.config = load_default_config()
        self._font_hud = self.pygame.font.Font(None, 28)
        self._font_prompt = self.pygame.font.Font(None, 38)
        self._font_title = self.pygame.font.Font(None, 64)
        self._directions = load_directions()

    def _text(self, text: str, x: int, y: int, *, prompt: bool = False, color: tuple[int, int, int] = TEXT, center: bool = False) -> None:
        font = self._font_prompt if prompt else self._font_hud
        image = font.render(text, True, color)
        rect = image.get_rect()
        rect.midtop = (x, y) if center else rect.topleft
        if not center:
            rect.topleft = (x, y)
        self.surface.blit(image, rect)

    def draw(self, state: GameState, *, diagnostic: bool) -> None:
        pg = self.pygame
        self.surface.fill(BACKGROUND)
        pg.draw.rect(self.surface, GROUND, (0, 552, 800, 48))
        for entity in state.entities:
            x, y = _px(entity.pos.x_q), _px(entity.pos.y_q)
            if isinstance(entity, Projectile):
                pg.draw.circle(self.surface, ACCENT, (x, y), 3)
            elif isinstance(entity, Helicopter):
                pg.draw.rect(self.surface, HOSTILE, (x - 32, y - 12, 64, 24), border_radius=7)
                pg.draw.line(self.surface, TEXT, (x - 38, y - 17), (x + 38, y - 17), 3)
                pg.draw.polygon(self.surface, HOSTILE, ((x - 32, y), (x - 45, y + 8), (x - 31, y + 10)))
            elif isinstance(entity, Parachutist):
                pg.draw.circle(self.surface, WARNING, (x, y - 8), 5)
                pg.draw.line(self.surface, WARNING, (x, y - 3), (x, y + 12), 4)
                if entity.body_state is BodyState.CANOPY_DESCENT:
                    pg.draw.arc(self.surface, ACCENT, (x - 15, y - 30, 30, 12), 3.14, 6.28, 3)
                    pg.draw.line(self.surface, ACCENT, (x - 12, y - 22), (x - 3, y - 10), 2)
                    pg.draw.line(self.surface, ACCENT, (x + 12, y - 22), (x + 3, y - 10), 2)
            elif isinstance(entity, Bomber):
                pg.draw.polygon(self.surface, HOSTILE, ((x - 36, y), (x - 12, y - 14), (x + 36, y), (x - 12, y + 14)))
                pg.draw.rect(self.surface, WARNING, (x - 9, y - 4, 18, 8))
            elif isinstance(entity, Bomb):
                pg.draw.circle(self.surface, WARNING, (x, y), 6)
                pg.draw.line(self.surface, HOSTILE, (x, y - 10), (x, y - 5), 2)

        config = self.config
        assert config is not None
        pivot = (_px(int(config.cannon.pivot_x_q)), _px(int(config.cannon.pivot_y_q)))
        direction = self._directions[state.cannon_angle_deg]
        tip = (pivot[0] + direction[0] * 38 // (1 << 30), pivot[1] + direction[1] * 38 // (1 << 30))
        pg.draw.rect(self.surface, ACCENT, (pivot[0] - 28, pivot[1], 56, 24), border_radius=5)
        pg.draw.line(self.surface, TEXT, pivot, tip, 8)
        pg.draw.circle(self.surface, WARNING, pivot, 8)

        pg.draw.rect(self.surface, PANEL, (0, 0, 800, 42))
        self._text(f"Score {state.score}", 14, 9)
        self._text(f"L{state.difficulty}", 365, 9, color=ACCENT)
        self._text(f"Left {state.left_count}/6   Right {state.right_count}/6", 530, 9)

        if state.app_state is AppState.START:
            self._overlay_start()
        elif state.app_state is AppState.GAME_OVER:
            self._overlay_game_over(state)
        if diagnostic:
            self._diagnostic(state)

    def _overlay_start(self) -> None:
        pg = self.pygame
        pg.draw.rect(self.surface, PANEL, (85, 95, 630, 375), border_radius=18)
        title = self._font_title.render("OPERATION SKYSHIELD", True, ACCENT)
        self.surface.blit(title, title.get_rect(midtop=(400, 125)))
        lines = (
            "Defend the cannon: shoot airborne threats",
            "Left / Right — aim     Space — fire",
            "Six surviving landers on either side ends the session",
            "A bomb striking the cannon also ends the session",
        )
        for index, line in enumerate(lines):
            self._text(line, 400, 215 + index * 42, prompt=index == 0, center=True)
        self._text("Enter: Start     Esc: Exit", 400, 405, prompt=True, color=WARNING, center=True)

    def _overlay_game_over(self, state: GameState) -> None:
        pg = self.pygame
        pg.draw.rect(self.surface, PANEL, (155, 145, 490, 300), border_radius=18)
        title = self._font_title.render("GAME OVER", True, WARNING)
        self.surface.blit(title, title.get_rect(midtop=(400, 175)))
        causes = {"BOMB": "Cannon hit by bomb", "LEFT_OVERRUN": "Left side overrun", "RIGHT_OVERRUN": "Right side overrun"}
        cause = causes.get(state.terminal_cause.value if state.terminal_cause else "", "Session complete")
        self._text(cause, 400, 255, prompt=True, center=True)
        self._text(f"Final score {state.score}   Left {state.left_count}/6   Right {state.right_count}/6", 400, 310, center=True)
        self._text("Enter: Restart     Esc: Exit", 400, 370, prompt=True, color=ACCENT, center=True)

    def _diagnostic(self, state: GameState) -> None:
        self.pygame.draw.rect(self.surface, (0, 0, 0), (8, 50, 315, 92))
        self._text(f"tick {state.tick}  rng {state.rng_state}", 16, 58)
        self._text(f"entities {len(state.entities)}  pending {len(state.pending_releases)}", 16, 84)
        self._text(f"next H {state.spawn_deadlines.helicopter_tick}  B {state.spawn_deadlines.bomber_tick}", 16, 110)
