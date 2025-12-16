import os

MODELS_DIR = "models"

def get_models():
    if not os.path.exists(MODELS_DIR):
        os.makedirs(MODELS_DIR)

    return [
        name for name in os.listdir(MODELS_DIR)
        if os.path.isdir(os.path.join(MODELS_DIR, name))
    ]
