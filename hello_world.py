import tkinter as tk


def main():
    root = tk.Tk()
    root.title("Hello World")
    tk.Label(root, text="hello world!").pack(padx=20, pady=20)
    root.mainloop()


if __name__ == "__main__":
    main()
