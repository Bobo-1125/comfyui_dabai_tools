"""Top-level package for comfyui_dabai_tools."""

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
]

__author__ = """Dabai"""
__email__ = "xiaozhe1925@gmail.com"
__version__ = "0.0.1"

from .src.comfyui_dabai_tools.nodes import NODE_CLASS_MAPPINGS
from .src.comfyui_dabai_tools.nodes import NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "./web"
