class PageRepoWriter:
    @staticmethod
    def write(page_name, code):
        path = f"pages/{page_name.lower()}.py"
        with open(path, "w", encoding="utf-8") as f:
            f.write(code)