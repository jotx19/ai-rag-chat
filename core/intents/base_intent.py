class BaseIntent:
    def __init__(self, llm):
        self.llm = llm

    def can_handle(self, query: str) -> bool:
        raise NotImplementedError

    def handle(self, query: str) -> str:
        raise NotImplementedError
