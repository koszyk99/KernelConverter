import threading
import tkinter as tk
from pathlib import Path
from pdfconv.converters import CONVERTERS, convert_file
from tkinterdnd2 import DND_FILES, TkinterDnD
from tkinter import messagebox, filedialog

def main() -> None:
    root = TkinterDnD.Tk()
    root.title("PDF Converter")
    root.geometry("500x450")

    files: list[Path] = []
    out_var = tk.StringVar(value="")
    listbox = tk.Listbox(root, height=8)
    listbox.pack(fill="both", expand=True, padx=10, pady=10)

    def add_path(raw_path):
        for raw in root.tk.splitlist(raw_path):
            path = Path(raw)
            if path in files:
                continue
            if not path.is_file():
                continue
            if path.suffix.lower() not in CONVERTERS:
                continue
            if path in files:
                continue
            files.append(path)
            listbox.insert("end", path.name)

    def on_drop(event):
        add_path(root.tk.splitlist(event.data))

    def worker(to_convert, out_folder):
        errors = []
        for file in to_convert:
            target_folder = Path(out_folder) if out_folder else file.parent
            try:
                convert_file(file, target_folder)
            except Exception as e:
                errors.append(f"Error converting {file.name}: {e}")
        root.after(0, finish, errors, len(to_convert))    

    def finish(errors, total):
        convert_button.config(state="normal")
        status.config(text="Ready")
        if errors:
            messagebox.showerror("Conversion Errors", "\n".join(errors))
        else:
            messagebox.showinfo("Conversion Complete", f"Successfully converted {total} files.")

    def on_convert():
        if not files:
            messagebox.showwarning("No Files", "Please drop some PDF files to convert.")
            return
        convert_button.config(state="disabled")
        status.config(text="Converting...")
        threading.Thread(target=worker, args=(list(files), out_var.get()), daemon=True).start()

    def on_add():
        paths = filedialog.askopenfilenames(title="Select files")
        add_path(paths)

    def on_clear():
        files.clear()
        listbox.delete(0, "end")

    def on_choose_folder():
        folder = filedialog.askdirectory(title="Select output folder")
        if folder:
            out_var.set(folder)

    label = tk.Label(root, text="Drop zone", font=("Arial", 16))
    label.pack(pady=20)
    label.drop_target_register(DND_FILES)
    label.dnd_bind('<<Drop>>', on_drop)

    add_button = tk.Button(root, text="Add Files", command=on_add)
    add_button.pack(pady=5)

    clear_button = tk.Button(root, text="Clear List", command=on_clear)
    clear_button.pack(pady=5)

    out_label = tk.Label(root, textvariable=out_var, fg="gray")
    out_label.pack()

    folder_button = tk.Button(root, text="Choose Output folder", command=on_choose_folder)
    folder_button.pack(pady=5)

    convert_button = tk.Button(root, text="Convert PDF", command=on_convert)
    convert_button.pack(pady=5)

    exit_button = tk.Button(root, text="Exit", command=root.quit)
    exit_button.pack(pady=5)

    status = tk.Label(root, text="Ready")
    status.pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()