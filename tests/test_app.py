import pytest
import json

pygame = pytest.importorskip("pygame")

from operation_skyshield.app import run_app
from operation_skyshield.config import load_default_config
from operation_skyshield.diagnostics import encode_summary, project_interactive


def test_dummy_video_start_then_clean_close(monkeypatch) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    frames = iter(([], [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, repeat=False)], [], [pygame.event.Event(pygame.QUIT)]))
    result = run_app(load_default_config(), event_source=lambda: next(frames, [pygame.event.Event(pygame.QUIT)]), max_frames=8)
    assert result.status == 0 and result.rendered_frames >= 2
    summary = json.loads(encode_summary(project_interactive(result, config=load_default_config())))
    assert summary["mode"] == "interactive"
    assert summary["rendered_frames"] == result.rendered_frames
    assert summary["ordered_event_linkage"]["record_count"] == result.event_count
