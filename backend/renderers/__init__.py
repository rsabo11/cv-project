from typing import Callable, Dict
from .classic import render as classic_render
from .modern  import render as modern_render
from .minimal import render as minimal_render
from .modern_plus  import render as modern_plus_render

Renderer = Callable[[object], bytes]

_RENDERERS: Dict[str, Renderer] = {
    "classic": classic_render,
    "modern":  modern_render,
    "minimal": minimal_render,
    "modern_plus": modern_plus_render
}

def get_renderer(name: str) -> Callable:
    return _RENDERERS.get((name or "classic").lower(), classic_render)