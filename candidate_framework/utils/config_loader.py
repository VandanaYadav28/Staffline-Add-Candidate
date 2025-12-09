import json
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CONFIG_PATH = os.path.join(ROOT_DIR, 'config', 'config.json')

with open(CONFIG_PATH) as config_file:
    config = json.load(config_file)
