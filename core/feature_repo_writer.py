class FeatureRepoWriter:
    @staticmethod
    def write(src, code):
        name = f"features/auto_{src.lower()}.feature"
        with open(name, "w", encoding="utf-8") as f:
            f.write(code)
