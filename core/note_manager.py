import os
import glob


class NoteManager:
    def __init__(self, notes_dir):
        self._dir = notes_dir
        os.makedirs(self._dir, exist_ok=True)

    def _filepath(self, date_str):
        return os.path.join(self._dir, f"{date_str}.md")

    def create_note(self, date_str):
        filepath = self._filepath(date_str)
        if not os.path.exists(filepath):
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(f"# {date_str} 学习记录\n\n")

    def read_note(self, date_str):
        filepath = self._filepath(date_str)
        if not os.path.exists(filepath):
            return ""
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()

    def save_note(self, date_str, content):
        filepath = self._filepath(date_str)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    def delete_note(self, date_str):
        filepath = self._filepath(date_str)
        if os.path.exists(filepath):
            os.remove(filepath)

    def list_all_notes(self):
        pattern = os.path.join(self._dir, "*.md")
        files = glob.glob(pattern)
        result = []
        for f in files:
            basename = os.path.basename(f)
            date_str = basename.replace(".md", "")
            result.append((date_str, f))
        result.sort(key=lambda x: x[0], reverse=True)
        return result

    def search(self, keyword):
        results = []
        for date_str, filepath in self.list_all_notes():
            with open(filepath, "r", encoding="utf-8") as f:
                for line in f:
                    if keyword in line:
                        results.append((date_str, line.strip()))
        return results

    def get_stats(self):
        notes = self.list_all_notes()
        total_chars = 0
        for _, filepath in notes:
            with open(filepath, "r", encoding="utf-8") as f:
                total_chars += len(f.read())
        return {
            "total_notes": len(notes),
            "total_chars": total_chars,
        }
