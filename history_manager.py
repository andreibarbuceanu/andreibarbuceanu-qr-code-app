class HistoryManager:
    def __init__(self, max_history=10):
        self.max_history = max_history
        self.items = []

    def add(self, text: str):
        text = (text or "").strip()
        if not text:
            return

        if text in self.items:
            self.items.remove(text)

        self.items.insert(0, text)

        if len(self.items) > self.max_history:
            self.items = self.items[: self.max_history]

    def refresh_listbox(self, listbox):
        listbox.delete(0, "end")
        for item in self.items:
            listbox.insert("end", item)

    def get_by_index(self, idx: int):
        if 0 <= idx < len(self.items):
            return self.items[idx]
        return None
