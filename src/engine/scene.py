"""Base class for all game scenes."""
from abc import ABC, abstractmethod
import pygame

class Scene(ABC):
    def __init__(self, game):
        self.game = game

    @abstractmethod
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def render(self, screen: pygame.Surface) -> None:
        pass

    def on_enter(self) -> None:
        pass

    def on_exit(self) -> None:
        pass