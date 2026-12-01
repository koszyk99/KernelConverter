import tkinter as tk
from pathlib import Path
from pdfconv.converters import CONVERTERS
from tkinterdnd2 import DND_FILES, TkinterDnD

def main() -> None:
    root = TkinterDnD.Tk()
    root.title("PDF Converter")
    root.geometry("500x300")

    files: list[Path] = []
    listbox = tk.Listbox(root, height=8)
    listbox.pack(fill="both", expand=True, padx=10, pady=10)

    def on_drop(event):
        for raw in root.tk.splitlist(event.data):
            path = Path(raw)
            if not path.is_file():
                continue
            if path.suffix.lower() not in CONVERTERS:
                continue
            files.append(path)
            listbox.insert("end", path.name)

    label = tk.Label(root, text="Drop zone", font=("Arial", 16))
    label.pack(pady=20)
    label.drop_target_register(DND_FILES)
    label.dnd_bind('<<Drop>>', on_drop)

    convert_button = tk.Button(root, text="Convert PDF", command=lambda: print("Convert button clicked"))
    convert_button.pack(pady=10)

    exit_button = tk.Button(root, text="Exit", command=root.quit)
    exit_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()