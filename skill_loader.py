class SkillLoader:
    def __init__(self, filepath: str = "skill.md"):
        self.filepath = filepath

    def load(self) -> str:
        with open(self.filepath, "r") as f:
            content = f.read()

        parts = content.split("---")
        instructions = parts[2].strip()
        return instructions