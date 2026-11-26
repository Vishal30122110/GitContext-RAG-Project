from pydantic import BaseModel

class Chunk(BaseModel):
    repo : str
    type : str
    path : str | None = None
    symbol : str | None = None
    start_line : int | None = None
    end_line : int | None = None
    text : str 
    code : str 
    commit_shas : list[str]=[]


class Source(BaseModel):
    path: str
    lines: str | None
    symbol: str | None
    commit: str | None
    github_url: str | None

class AskResponse(BaseModel):
    answer: str
    sources: list[Source]