import tkinter as tk
from pathlib import Path
from pdfconv.converters import CONVERTERS, convert_file
from tkinterdnd2 import DND_FILES, TkinterDnD
from tkinter import messagebox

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
            if path in files:
                continue
            if not path.is_file():
                continue
            if path.suffix.lower() not in CONVERTERS:
                continue
            files.append(path)
            listbox.insert("end", path.name)

    def on_convert():
        if not files:
            messagebox.showwarning("No files", "Please drop some files to convert.")
            return
        errors = []    
        for file in files:
            try:
                convert_file(file, file.parent)
            except Exception as e:
                errors.append(f"{file.name}: {e}")
        if errors:
            messagebox.showwarning("Conversion Error", "\n".join(errors))
        else:
            messagebox.showinfo("Success", f"Successfully converted {len(files)} files.")

    label = tk.Label(root, text="Drop zone", font=("Arial", 16))
    label.pack(pady=20)
    label.drop_target_register(DND_FILES)
    label.dnd_bind('<<Drop>>', on_drop)

    convert_button = tk.Button(root, text="Convert PDF", command=on_convert)
    convert_button.pack(pady=10)

    exit_button = tk.Button(root, text="Exit", command=root.quit)
    exit_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()