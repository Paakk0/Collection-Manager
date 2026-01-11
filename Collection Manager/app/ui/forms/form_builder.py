import tkinter as tk
from tkinter import filedialog
from tkcalendar import DateEntry
from app.database.models.entities import ENTITY_REGISTRY


def create_card(parent, title: str):
    outer = tk.Frame(parent, bg="#2E2E2E")
    outer.pack(fill="x", padx=12, pady=8)

    inner = tk.Frame(outer, bg="#232323", highlightthickness=1,
                     highlightbackground="#333")
    inner.pack(fill="x", padx=1, pady=1)

    tk.Label(inner,
             text=title,
             bg="#232323",
             fg="#FFFFFF",
             font=("Segoe UI", 10, "bold")
             ).pack(anchor="w", padx=10, pady=(6, 3))

    return inner


def create_entry(parent, width=40):
    entry = tk.Entry(parent,
                     bg="#3A3A3A",
                     fg="#FFFFFF",
                     insertbackground="white",
                     relief="flat",
                     width=width)
    entry.pack(fill="x", padx=10, pady=5)
    return entry


def create_textbox(parent, height=3):
    textbox = tk.Text(parent,
                      height=height,
                      wrap="word",
                      bg="#3A3A3A",
                      fg="#FFFFFF",
                      relief="flat")
    textbox.pack(fill="both", expand=True, padx=10, pady=6)
    return textbox


def create_listbox(parent, items, title):
    frame = tk.Frame(parent, bg="#232323")
    frame.pack(side="left", expand=True, fill="both", padx=5)

    tk.Label(frame, text=title, bg="#232323", fg="white").pack(anchor="w")

    listbox = tk.Listbox(frame,
                         height=5,
                         selectmode="multiple",
                         bg="#3A3A3A",
                         fg="#FFFFFF",
                         relief="flat",
                         highlightthickness=0,
                         exportselection=False)
    listbox.pack(fill="both", expand=True)

    for item in items:
        listbox.insert(tk.END, item)

    return listbox


def create_date_entry(parent):
    date_entry = DateEntry(parent,
                           width=18,
                           date_pattern="yyyy-mm-dd",
                           background="#3A3A3A",
                           foreground="#FFFFFF",
                           borderwidth=0)
    date_entry.pack(anchor="w", padx=10, pady=6)
    return date_entry


def create_submit_button(parent, command):
    button = tk.Button(parent,
                       text="Submit",
                       bg="#531253",
                       fg="white",
                       activebackground="#6A1A6A",
                       relief="flat",
                       padx=12,
                       pady=6,
                       command=command)
    button.pack(pady=18)
    return button


def select_images_dialog():
    files = filedialog.askopenfilenames(title="Select images...",
                                        filetypes=[("Images", "*.png;*.jpg")])
    return list(files)


def build_extra_fields(container, category):
    extra_fields = ENTITY_REGISTRY.get(category)["extra_fields"]
    result = {}

    for field in extra_fields:
        row = tk.Frame(container, bg="#232323")
        row.pack(fill="x", padx=10, pady=4)

        tk.Label(row,
                 text=f"{field.capitalize()}:",
                 bg="#232323",
                 fg="white",
                 width=14,
                 anchor="w").pack(side="left")

        entry = tk.Entry(row,
                         bg="#3A3A3A",
                         fg="white",
                         relief="flat")
        entry.pack(side="left", fill="x", expand=True)

        result[field] = entry

    return result
