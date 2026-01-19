import tkinter as tk
from tkinter import filedialog, messagebox
import datetime
import os
import json

# File to store user preferences (save location)
CONFIG_FILE = "quicklog_config.json"

class QuickLogApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QuickLog")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        # 1. Load existing config or set defaults
        self.save_path = self.load_config()

        # 2. GUI Elements
        # Label
        self.label = tk.Label(root, text="What's on your mind?", font=("Arial", 12))
        self.label.pack(pady=10)

        # Text Input Area
        self.text_entry = tk.Text(root, height=5, width=40, font=("Arial", 10))
        self.text_entry.pack(pady=5)
        # Bind the "Enter" key to trigger the save function
        self.text_entry.bind("<Return>", self.save_log_event)

        # Save Button
        self.save_btn = tk.Button(root, text="Log It", command=self.save_log, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.save_btn.pack(pady=10)

        # Status Bar (to show where it saves)
        self.status_label = tk.Label(root, text=self.get_status_text(), font=("Arial", 8), fg="gray")
        self.status_label.pack(side=tk.BOTTOM, pady=5)

        # Menu Bar (for Settings)
        self.menu_bar = tk.Menu(root)
        self.root.config(menu=self.menu_bar)
        
        # Settings Menu
        self.settings_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Settings", menu=self.settings_menu)
        self.settings_menu.add_command(label="Change Save Location...", command=self.change_save_location)
        self.settings_menu.add_separator()
        self.settings_menu.add_command(label="About", command=self.show_about)

    def load_config(self):
        """Loads the save path from a config file. Defaults to Desktop if not found."""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as f:
                    data = json.load(f)
                    return data.get("save_path", os.path.expanduser("~/Desktop/quicklog.txt"))
            except:
                pass
        return os.path.expanduser("~/Desktop/quicklog.txt")

    def save_config(self, path):
        """Saves the user's preferred path to a config file."""
        with open(CONFIG_FILE, "w") as f:
            json.dump({"save_path": path}, f)

    def get_status_text(self):
        """Returns a formatted string of where the file is saving."""
        return f"Saving to: {os.path.basename(self.save_path)}"

    def change_save_location(self):
        """Opens a dialog for the user to pick a new file location."""
        # Explain the "Online" feature here
        messagebox.showinfo("Cloud Sync Tip", "To sync with online accounts, select a file inside your Google Drive, OneDrive, or Dropbox folder!")
        
        file_path = filedialog.asksaveasfilename(
            title="Select where to save your QuickLog",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("Markdown Files", "*.md"), ("All Files", "*.*")],
            initialfile="quicklog.txt"
        )
        
        if file_path:
            self.save_path = file_path  
            self.save_config(file_path)
            self.status_label.config(text=self.get_status_text())
            messagebox.showinfo("Success", f"Location updated!\nFile will be saved to:\n{self.save_path}")

    def save_log_event(self, event):
        """Wrapper to handle the Enter key event."""
        self.save_log()
        return "break" # Prevents the newline from being added to the text box

    def save_log(self):
        content = self.text_entry.get("1.0", tk.END).strip()
        
        if not content:
            return # Don't save empty notes

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"\n[{timestamp}] {content}\n" + "-"*40

        try:
            with open(self.save_path, "a") as f:
                f.write(entry)
            
            # clear the text box after saving
            self.text_entry.delete("1.0", tk.END)
            
            # Flash a quick success message on the status bar
            original_text = self.status_label.cget("text")
            self.status_label.config(text="✅ Saved!", fg="green")
            self.root.after(2000, lambda: self.status_label.config(text=original_text, fg="gray"))
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file:\n{e}")

    def show_about(self):
        messagebox.showinfo("About", "QuickLog v1.0\nWeek 1/52 Project\n\nBuilt to cure brain fog.")

if __name__ == "__main__":
    root = tk.Tk()
    app = QuickLogApp(root)
    root.mainloop()