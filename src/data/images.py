from pathlib import Path
import os

#function returning image path 
def get_image_path(article_id: int, root: Path) -> Path:
    """Return the path to an article's image under the H&M image folder layout."""
    article_id_str = f"{article_id:010d}"
    return root / article_id_str[:3] / f"{article_id_str}.jpg"

def has_image(article_id: int, root: Path) -> bool:
    """Return True if the article's image file exists under root."""
    return os.path.isfile(get_image_path(article_id, root))