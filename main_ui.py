# app.py
from __future__ import annotations
from pathlib import Path
import random
import sys
import tkinter as tk
from tkinter import messagebox
import tomllib


def resource_path(rel: str) -> Path:
    # When frozen, PyInstaller sets sys._MEIPASS to the temp bundle dir
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
    return (base / rel).resolve()


TOML_PATH = resource_path("content/message_parts.toml")


def load_data() -> dict:
    try:
        with TOML_PATH.open("rb") as f:
            return tomllib.load(f)
    except FileNotFoundError:
        messagebox.showerror("Missing file", f"Could not find: {TOML_PATH}")
        sys.exit(1)
    except Exception as e:
        messagebox.showerror("TOML error", f"Failed to parse TOML: {e}")
        sys.exit(1)


def create_message(
    template_1: str,
    word_1: str,
    conjunction: str | None = None,
    template_2: str | None = None,
    word_2: str | None = None,
) -> str:
    part_1 = template_1.replace("_", word_1)
    if conjunction and template_2 and word_2:
        return part_1 + " " + conjunction + " " + template_2.replace("_", word_2)
    return part_1


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Random E-Ring Msg")
        self.geometry("300x300")
        self.resizable(True, True)

        self.data = load_data()
        self.templates = self.data["templates"]
        self.conjunctions = self.data["conjunctions"]
        self.all_words = [
            *self.data["enemies"],
            *self.data["people"],
            *self.data["things"],
            *self.data["battle_tactics"],
            *self.data["actions"],
            *self.data["situations"],
            *self.data["places"],
            *self.data["directions"],
            *self.data["affinities"],
            *self.data["concepts"],
            *self.data["phrases"],
        ]

        # UI
        top = tk.Frame(self, padx=10, pady=10)
        top.pack(fill="x")

        self.allow_second = tk.BooleanVar(value=True)
        tk.Checkbutton(
            top, text="Allow second clause", variable=self.allow_second
        ).pack(anchor="w")

        btns = tk.Frame(top)
        btns.pack(fill="x", pady=(8, 0))
        tk.Button(btns, text="Generate", command=self.on_generate).pack(side="left")
        tk.Button(btns, text="Copy", command=self.on_copy).pack(side="left", padx=8)

        self.out = tk.Text(self, height=5, wrap="word", padx=10, pady=10)
        self.out.pack(fill="both", expand=True)
        self.out.insert("1.0", "Click Generate to create a message.")
        self.out.configure(state="disabled")

    def on_generate(self) -> None:
        conjunction = None
        if self.allow_second.get():
            # weight toward None
            conjunction = random.choice([None, None, None, *self.conjunctions])

        msg = create_message(
            template_1=random.choice(self.templates),
            word_1=random.choice(self.all_words),
            conjunction=conjunction,
            template_2=random.choice(self.templates),
            word_2=random.choice(self.all_words),
        )
        self._set_output(msg)

    def on_copy(self) -> None:
        text = self._get_output()
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update()  # keep on clipboard after app closes
        messagebox.showinfo("Copied", "Message copied to clipboard.")

    def _set_output(self, text: str) -> None:
        self.out.configure(state="normal")
        self.out.delete("1.0", "end")
        self.out.insert("1.0", text)
        self.out.configure(state="disabled")

    def _get_output(self) -> str:
        return self.out.get("1.0", "end-1c")


if __name__ == "__main__":
    App().mainloop()
