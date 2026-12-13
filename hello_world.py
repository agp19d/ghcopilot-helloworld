import tkinter as tk


class HelloWorldApp:
    """Build and run the Tkinter greeting application."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.name_entry: tk.Entry
        self._build_ui()

    def _build_ui(self) -> None:
        self.root.title("Hello World")
        tk.Label(self.root, text="hello world!").pack(padx=20, pady=20)

        self.name_entry = tk.Entry(self.root)
        self.name_entry.pack(padx=20, pady=20)

        tk.Button(self.root, text="Submit", command=self.greet_user).pack(
            padx=20, pady=20
        )

    def greet_user(self) -> None:
        name = self.name_entry.get()
        tk.Label(self.root, text=f"Hello, {name}!").pack(padx=20, pady=20)

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    app = HelloWorldApp(tk.Tk())
    app.run()


if __name__ == "__main__":
    main()
