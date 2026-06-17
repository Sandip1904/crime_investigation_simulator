"""
Asset loader with fallback generation for all required resources.
Ensures the game never crashes due to missing files.
"""
import pygame
import logging
from pathlib import Path
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

class AssetLoader:
    def __init__(self, base_path: Path = Path("assets")):
        self.base_path = base_path
        self._font_cache: Dict[str, pygame.font.Font] = {}
        self._image_cache: Dict[str, pygame.Surface] = {}
        self._sound_cache: Dict[str, pygame.mixer.Sound] = {}
        # Ensure directories exist
        for sub in ["images", "audio", "fonts"]:
            (self.base_path / sub).mkdir(parents=True, exist_ok=True)

    def load_image(self, name: str, size: tuple[int, int] = (64, 64),
                   color: tuple[int, int, int] = (100, 100, 100)) -> pygame.Surface:
        """Load image or generate a colored rectangle as fallback."""
        if name in self._image_cache:
            return self._image_cache[name]
        img_path = self.base_path / "images" / name
        try:
            if img_path.exists():
                img = pygame.image.load(str(img_path)).convert_alpha()
            else:
                logger.debug(f"Image '{name}' not found, generating placeholder")
                img = pygame.Surface(size, pygame.SRCALPHA)
                img.fill(color)
        except Exception as e:
            logger.warning(f"Failed to load image {name}: {e}. Using placeholder.")
            img = pygame.Surface(size, pygame.SRCALPHA)
            img.fill(color)
        self._image_cache[name] = img
        return img

    def load_font(self, name: str, size: int) -> pygame.font.Font:
        """Load font or use system default."""
        key = f"{name}_{size}"
        if key in self._font_cache:
            return self._font_cache[key]
        font_path = self.base_path / "fonts" / name
        try:
            if font_path.exists():
                font = pygame.font.Font(str(font_path), size)
            else:
                font = pygame.font.Font(None, size)
        except Exception as e:
            logger.warning(f"Font loading failed: {e}, using default")
            font = pygame.font.Font(None, size)
        self._font_cache[key] = font
        return font

    def load_sound(self, name: str) -> Optional[pygame.mixer.Sound]:
        """Load sound or return None (silent fallback)."""
        if name in self._sound_cache:
            return self._sound_cache[name]
        sound_path = self.base_path / "audio" / name
        try:
            if not pygame.mixer.get_init():
                logger.debug("Mixer not initialized, cannot load sound")
                return None
            if sound_path.exists():
                sound = pygame.mixer.Sound(str(sound_path))
                self._sound_cache[name] = sound
                return sound
            else:
                logger.debug(f"Sound '{name}' not found, silent fallback")
                return None
        except Exception as e:
            logger.warning(f"Failed to load sound {name}: {e}")
            return None