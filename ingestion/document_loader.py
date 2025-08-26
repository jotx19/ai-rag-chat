class DocumentLoader:
    @staticmethod
    def load_from_file(filepath: str) -> str:
        with open(filepath, "r") as f:
            return f.read()
