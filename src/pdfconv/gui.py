import tkinter as tk

def main() -> None:
    root = tk.Tk()
    root.title("PDF Converter")
    root.geometry("500x300")

    label = tk.Label(root, text="Here will be drop zone", font=("Arial", 16))
    label.pack(pady=20)

    convert_button = tk.Button(root, text="Convert PDF", command=lambda: print("Convert button clicked"))
    convert_button.pack(pady=10)

    exit_button = tk.Button(root, text="Exit", command=root.quit)
    exit_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()