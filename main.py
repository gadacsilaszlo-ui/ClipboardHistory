import tkinter as tk
import pyperclip
import csv
from tkinter import ttk
from tkinter import filedialog
from gl_clipboard import GLClipboard


def gl_remove_item():
    selected_item = history_table.selection()

    if selected_item:
        index = history_table.index(selected_item[0])
        app.remove_from_history(index)
        history_table.delete(selected_item[0])
        gl_update_count()


def gl_update_clipboard_history():
    new_item = app.get_new_clipboard_text()

    if new_item:
        timestamp = app.history[-1][0]
        display_time = timestamp.strftime("%Y-%m-%d %H:%M:%S")

        preview_text = " ↵ ".join(new_item.splitlines())
        if len(preview_text) > 50:
            preview_text = preview_text[:47] + "..."

        history_table.insert("", tk.END, values=(display_time, preview_text))
        gl_update_count()

    root.after(1000, gl_update_clipboard_history)


def gl_copy_item():
    selected_item = history_table.selection()

    if selected_item:
        index = history_table.index(selected_item[0])
        item_text = app.history[index][1]
        pyperclip.copy(item_text)
        app.last_clipboard = item_text


def gl_clear_history():
    app.clear_history()

    for item in history_table.get_children():
        history_table.delete(item)

    gl_update_count()


def gl_update_count():
    count = len(history_table.get_children())
    count_label.config(text=f"History items: {count}")


def gl_export_csv():
    filename = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")]
    )

    if not filename:
        return

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        writer.writerow(["Timestamp", "Copied text"])

        for timestamp, text in app.history:
            writer.writerow([
                timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                text
            ])


app = GLClipboard()
root = tk.Tk()
root.title("Clipboard History")
root.geometry("500x400")

status_text = "Active" if pyperclip.is_available() else "Unavailable"
label = tk.Label(root, text=f"Clipboard History Logger ({status_text})")
label.pack(pady=20)

count_label = tk.Label(root, text="History items: 0")
count_label.pack()

table_frame = tk.Frame(root)
table_frame.pack(pady=10, padx=10, fill="both", expand=True)
history_table = ttk.Treeview(table_frame, columns=("time", "text"), show="headings")
history_table.heading("time", text="Time")
history_table.heading("text", text="Copied text")
history_table.column("time", width=150)
history_table.column("text", width=330)
scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=history_table.yview)
history_table.configure(yscrollcommand=scrollbar.set)
history_table.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

button_frame = ttk.Frame(root)
button_frame.pack(pady=10)
delete_button = ttk.Button(button_frame, text="Delete selected", command=gl_remove_item)
delete_button.pack(side="left", padx=5)
clear_button = ttk.Button(button_frame, text="Clear All", command=gl_clear_history)
clear_button.pack(side="left", padx=5)
export_button = ttk.Button(button_frame, text="Export CSV", command=gl_export_csv)
export_button.pack(side="left", padx=5)
copy_button = ttk.Button(button_frame, text="Copy selected", command=gl_copy_item)
copy_button.pack(side="left", padx=5)

history_table.bind("<Double-Button-1>", lambda event: gl_copy_item())

root.after(1000, gl_update_clipboard_history)

root.mainloop()