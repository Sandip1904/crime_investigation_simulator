"""Main game class managing scenes, state, and loop."""
import pygame
import sys
import logging
from pathlib import Path
from typing import Optional
from src.engine.scene import Scene
from src.scenes.menu_scene import MenuScene
from src.database.db_manager import DatabaseManager
from src.save.save_manager import SaveManager
from src.systems.statistics import Statistics
from src.systems.achievements import AchievementManager
from src.systems.reputation import ReputationManager
from src.utils.asset_loader import AssetLoader

logger = logging.getLogger(__name__)

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen_width = 1280
        self.screen_height = 720
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Crime Investigation Simulator")
        self.clock = pygame.time.Clock()
        self.running = True
        self.scene: Optional[Scene] = None
        self.asset_loader = AssetLoader()
        self.db = DatabaseManager()
        self.save_manager = SaveManager()
        self.statistics = Statistics(self.db)
        self.achievements = AchievementManager(self.db)
        self.reputation = ReputationManager()
        # Load or create player state
        self.player_data = self.save_manager.load_player_state()
        self.change_scene(MenuScene(self))

    def change_scene(self, new_scene: Scene):
        if self.scene:
            self.scene.on_exit()
        self.scene = new_scene
        self.scene.on_enter()

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000.0
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.quit()
            try:
                self.scene.handle_events(events)
                self.scene.update(dt)
                self.scene.render(self.screen)
                pygame.display.flip()
            except Exception as e:
                logger.error(f"Error in scene: {e}", exc_info=True)
                # Continue running despite errors

    def quit(self):
        self.running = False
        self.save_manager.save_player_state(self.player_data)
        self.db.close()
        pygame.quit()
        sys.exit()