import tkinter as tk
from tkinter import ttk


class ProgressPopup:
    def __init__(self, total_tests):
        """
        Author Name: Tejesh
        Method Name: __init__
        Method Description: Initializes the progress popup window using Tkinter, setting up the
                            UI components, themes, and initial progress state.
        Parameters: total_tests (int): The total number of tests to be executed for progress tracking.
        Return Type: None
        """
        self.root = tk.Tk()
        self.root.title("Test Execution Progress")
        self.root.attributes("-topmost", True)

        # New sizing and positioning logic
        width, height = 500, 200
        screen_width = self.root.winfo_screenwidth()
        # Places window at top right with a 20px margin
        self.root.geometry(f"{width}x{height}+{screen_width - width - 20}+20")
        self.root.config(bg="#2c3e50")

        # Font size decreased to 8
        self.label = tk.Label(self.root, text="Preparing Tests...", font=("Verdana", 8, "bold"), fg="white",
                              bg="#2c3e50")
        self.label.pack(pady=20)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("green.Horizontal.TProgressbar", foreground='#2ecc71', background='#2ecc71')

        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=400, mode="determinate",
                                        style="green.Horizontal.TProgressbar")
        self.progress["maximum"] = total_tests if total_tests > 0 else 1
        self.progress.pack(pady=10)

        self.status = tk.Label(self.root, text=f"0 / {total_tests} Completed", font=("Verdana", 8), fg="#bdc3c7",
                               bg="#2c3e50")
        self.status.pack()

    def update(self, count, test_name):
        """
        Author Name: Tejesh
        Method Name: update
        Method Description: Updates the progress bar value and status labels with the current
                            test information and refreshes the UI.
        Parameters: count (int): The current number of completed tests.
                    test_name (str): The name of the test currently being executed.
        Return Type: None
        """
        self.label.config(text=f"Running: {test_name}")
        self.status.config(text=f"{count} / {int(self.progress['maximum'])} Completed")
        self.progress["value"] = count
        self.root.update_idletasks()
        self.root.update()

    def close(self):
        """
        Author Name: Tejesh
        Method Name: close
        Method Description: Safely closes and destroys the Tkinter progress popup window.
        Parameters: None
        Return Type: None
        """
        self.root.destroy()
