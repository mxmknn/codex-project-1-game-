import pytest

pygame = pytest.importorskip("pygame")

from operation_skyshield.config import load_default_config
from operation_skyshield.render import Renderer
from operation_skyshield.simulation import initial_state


def test_renderer_draws_fixed_800x600_surface(monkeypatch) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    pygame.init()
    try:
        surface = pygame.Surface((800, 600))
        renderer = Renderer(pygame, surface)
        renderer.draw(initial_state(load_default_config()), diagnostic=False)
        assert surface.get_size() == (800, 600)
    finally:
        pygame.quit()
