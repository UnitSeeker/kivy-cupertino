"""Shared pytest fixtures for kivycupertino tests."""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
from typing import Generator, Any


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for test files."""
    temp_path = Path(tempfile.mkdtemp())
    try:
        yield temp_path
    finally:
        shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def temp_file(temp_dir: Path) -> Path:
    """Create a temporary file in the temp directory."""
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("test content")
    return temp_file_path


@pytest.fixture
def mock_app() -> Mock:
    """Mock Kivy App instance for testing."""
    app = MagicMock()
    app.root = MagicMock()
    app.get_application_config = MagicMock(return_value="test_config")
    return app


@pytest.fixture
def mock_widget() -> Mock:
    """Mock Kivy Widget instance for testing."""
    widget = MagicMock()
    widget.size = (100, 50)
    widget.pos = (0, 0)
    widget.parent = None
    widget.children = []
    widget.canvas = MagicMock()
    return widget


@pytest.fixture
def mock_clock() -> Mock:
    """Mock Kivy Clock for testing animations and scheduling."""
    clock = MagicMock()
    clock.schedule_once = MagicMock()
    clock.schedule_interval = MagicMock()
    clock.unschedule = MagicMock()
    return clock


@pytest.fixture
def mock_animation() -> Mock:
    """Mock Kivy Animation for testing animated transitions."""
    animation = MagicMock()
    animation.start = MagicMock()
    animation.stop = MagicMock()
    animation.cancel = MagicMock()
    return animation


@pytest.fixture
def sample_config() -> dict[str, Any]:
    """Sample configuration dictionary for testing."""
    return {
        "theme": {
            "primary_color": "#007AFF",
            "secondary_color": "#FF3B30",
            "background_color": "#F2F2F7",
            "text_color": "#000000",
        },
        "fonts": {
            "default_font": "San Francisco",
            "system_font_size": 17,
        },
        "animation": {
            "default_duration": 0.25,
            "curve": "ease_in_out",
        },
    }


@pytest.fixture
def mock_touch() -> Mock:
    """Mock Kivy Touch event for testing user interactions."""
    touch = MagicMock()
    touch.pos = (50, 25)
    touch.is_double_tap = False
    touch.time_start = 0.0
    touch.grab_current = None
    return touch


@pytest.fixture
def mock_canvas() -> Mock:
    """Mock Kivy Canvas for testing drawing operations."""
    canvas = MagicMock()
    canvas.clear = MagicMock()
    canvas.add = MagicMock()
    canvas.remove = MagicMock()
    return canvas


@pytest.fixture
def mock_texture() -> Mock:
    """Mock Kivy Texture for testing image operations."""
    texture = MagicMock()
    texture.width = 100
    texture.height = 100
    texture.flip_vertical = MagicMock()
    return texture


@pytest.fixture(autouse=True)
def setup_kivy_environment():
    """Setup minimal Kivy environment for testing without graphics."""
    import os
    # Set Kivy to use dummy providers for headless testing
    os.environ['KIVY_WINDOW'] = 'sdl2'
    os.environ['KIVY_GL_BACKEND'] = 'mock'
    
    # Prevent Kivy from creating actual windows
    try:
        import kivy
        from kivy.config import Config
        Config.set('graphics', 'width', '100')
        Config.set('graphics', 'height', '100')
        Config.set('graphics', 'show_cursor', '0')
        Config.set('kivy', 'log_level', 'critical')
    except ImportError:
        # Kivy not installed yet, this is fine for basic testing
        pass
    
    yield