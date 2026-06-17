"""
Crime Investigation Simulator – Main Entry Point
"""
import sys
import os
import logging
from pathlib import Path
from src.engine.game import Game
from src.utils.logger import setup_logging

def main():
    setup_logging()
    logging.info("Starting Crime Investigation Simulator")
    try:
        game = Game()
        game.run()
    except Exception as e:
        logging.critical(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()