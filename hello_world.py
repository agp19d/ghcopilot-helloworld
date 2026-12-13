"""Provide a small Tkinter application that greets a person by name."""

import tkinter as tk


class HelloWorldApp:
    """Build and manage the Tkinter greeting application."""

    def __init__(self, root: tk.Tk) -> None:
        """Initialize the application and create its widgets."""
        self.root = root
        self.name_entry: tk.Entry
        # Build the interface once, after the application state is initialized.
        self._build_ui()

    def _build_ui(self) -> None:
        """Create and arrange the application's title, input, and button."""
        self.root.title("Hello World")
        tk.Label(self.root, text="hello world!").pack(padx=20, pady=20)

        self.name_entry = tk.Entry(self.root)
        self.name_entry.pack(padx=20, pady=20)

        # The button reads the entered name and delegates greeting to the
        # application's event handler.
        tk.Button(self.root, text="Submit", command=self.greet_user).pack(
            padx=20, pady=20
        )

    def greet_user(self) -> None:
        """Read the name field and display a personalized greeting."""
        name = self.name_entry.get()
        tk.Label(self.root, text=f"Hello, {name}!").pack(padx=20, pady=20)

    def run(self) -> None:
        """Start the Tkinter event loop."""
        self.root.mainloop()


def main() -> None:
    """Create the root window and launch the greeting application."""
    app = HelloWorldApp(tk.Tk())
    app.run()


if __name__ == "__main__":
    main()
