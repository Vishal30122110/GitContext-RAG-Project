from inspect import FrameInfo
from pathlib import Path
from typing import Iterator
from git import Repo
from  gitcontext.src.gitcontext import config

def parse_repo(spec : str )->tuple[str,str]:
    spec = spec.strip().removesuffix("/").removesuffix(".git")
    """ 1.strip(): Removes any leading or 
    trailing whitespace (e.g., " pallets/flask " becomes "pallets/flask").
    2.removesuffix("/"): Removes a trailing slash if present
    (e.g., "pallets/flask/" becomes "pallets/flask").
    3.removesuffix(".git"): Strips .git from the end 
    if present (e.g., "pallets/flask.git" becomes "pallets/flask")."""
    for prefix in ("https://github.com/", "http://github.com/", "github.com/"):
        if spec.startswith(prefix):
            spec = spec[len(prefix):]
            break
    parts = spec.split("/")
    if len(parts) != 2 or not all(parts):
        raise ValueError(f"Expected 'owner/name' or a GitHub URL, got: {spec!r}")
    slug = f"{parts[0]}/{parts[1]}"
    return slug, f"https://github.com/{slug}.git"

def repo_path(slug : str)->Path:
    return Path(config.REPOS_DIR)/ slug.replace("/","__")