print("Config file loaded")
from config.environments import CONFIG, ENV

class Config:
    BASE_URL = CONFIG[ENV]["base_url"]
    BROWSER = CONFIG[ENV]["browser"]