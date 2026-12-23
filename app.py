import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import font as tkfont
import os
import sys


# Application window

root = tk.Tk()

root.geometry("1000x650")
root.minsize(600, 400)
root.title("Untitled - Python Notepad")


def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, filename)


# Application icon

icon_path = resource_path("notepad.ico")

if os.path.exists(icon_path):
    try:
        root.iconbitmap(icon_path)
    except tk.TclError:
        pass


# Application variables

current_file = None
is_modified = False

font_family = "Arial"
font_size = 12

word_wrap = True
current_theme = "Light"


# Font configuration

base_font = tkfont.Font(
    family=font_family,
    size=font_size
)

bold_font = tkfont.Font(
    family=font_family,
    size=font_size,
    weight="bold"
)

italic_font = tkfont.Font(
    family=font_family,
    size=font_size,
    slant="italic"
)

bold_italic_font = tkfont.Font(
    family=font_family,
    size=font_size,
    weight="bold",
    slant="italic"
)


# Theme configuration

themes = {
    "Light": {
        "background": "#ffffff",
        "foreground": "#222222",
        "insert": "#222222",
        "select_bg": "#cce5ff",
        "select_fg": "#000000",
        "menu_bg": "#f5f5f5",
        "menu_fg": "#222222",
        "status_bg": "#eeeeee"
    },

    "Dark": {
        "background": "#1e1e1e",
        "foreground": "#e6e6e6",
        "insert": "#ffffff",
        "select_bg": "#454545",
        "select_fg": "#ffffff",
        "menu_bg": "#292929",
        "menu_fg": "#ffffff",
        "status_bg": "#292929"
    }
}


def update_title():
    name = os.path.basename(current_file) if current_file else "Untitled"
    marker = "*" if is_modified else ""

    root.title(f"{marker}{name} - Python Notepad")


def update_status(event=None):
    line, column = text_area.index(tk.INSERT).split(".")

    characters = len(text_area.get("1.0", "end-1c"))

    status_bar.config(
        text=f"Ln {line}, Col {int(column) + 1} | Characters: {characters}"
    )


def on_text_modified(event=None):
    global is_modified

    if text_area.edit_modified():
        is_modified = True

        update_title()
        update_status()

        text_area.edit_modified(False)


def update_font():
    base_font.configure(
        family=font_family,
        size=font_size
    )

    bold_font.configure(
        family=font_family,
        size=font_size
    )

    italic_font.configure(
        family=font_family,
        size=font_size
    )

    bold_italic_font.configure(
        family=font_family,
        size=font_size
    )


def increase_font():
    global font_size

    if font_size < 40:
        font_size += 2
        update_formatting_fonts()


def decrease_font():
    global font_size

    if font_size > 8:
        font_size -= 2
        update_formatting_fonts()


def reset_font():
    global font_size

    font_size = 12
    update_formatting_fonts()


def set_font_size(size):
    global font_size

    font_size = size
    update_formatting_fonts()


def change_font(selected_font):
    global font_family

    font_family = selected_font
    update_formatting_fonts()


def toggle_bold():
    try:
        start = text_area.index("sel.first")
        end = text_area.index("sel.last")

        if "bold" in text_area.tag_names(start):
            text_area.tag_remove("bold", start, end)
            text_area.tag_remove("bold_italic", start, end)

            if "italic" in text_area.tag_names(start):
                text_area.tag_add("italic", start, end)

        else:
            if "italic" in text_area.tag_names(start):
                text_area.tag_remove("italic", start, end)
                text_area.tag_add("bold_italic", start, end)
            else:
                text_area.tag_add("bold", start, end)

    except tk.TclError:
        messagebox.showinfo("Bold", "Select some text first.")


def toggle_italic():
    try:
        start = text_area.index("sel.first")
        end = text_area.index("sel.last")

        if "italic" in text_area.tag_names(start):
            text_area.tag_remove("italic", start, end)
            text_area.tag_remove("bold_italic", start, end)

            if "bold" in text_area.tag_names(start):
                text_area.tag_add("bold", start, end)

        else:
            if "bold" in text_area.tag_names(start):
                text_area.tag_remove("bold", start, end)
                text_area.tag_add("bold_italic", start, end)
            else:
                text_area.tag_add("italic", start, end)

    except tk.TclError:
        messagebox.showinfo("Italic", "Select some text first.")


def update_formatting_fonts():
    update_font()

    text_area.tag_configure("bold", font=bold_font)
    text_area.tag_configure("italic", font=italic_font)
    text_area.tag_configure("bold_italic", font=bold_italic_font)


def apply_theme(theme_name):
    global current_theme

    current_theme = theme_name
    colors = themes[theme_name]

    root.configure(bg=colors["status_bg"])

    text_area.configure(
        bg=colors["background"],
        fg=colors["foreground"],
        insertbackground=colors["insert"],
        selectbackground=colors["select_bg"],
        selectforeground=colors["select_fg"]
    )

    text_frame.configure(bg=colors["background"])

    status_bar.configure(
        bg=colors["status_bg"],
        fg=colors["menu_fg"]
    )

    for menu in [
        menu_bar,
        file_menu,
        edit_menu,
        format_menu,
        view_menu,
        help_menu,
        font_menu,
        size_menu,
        theme_menu
    ]:
        menu.configure(
            background=colors["menu_bg"],
            foreground=colors["menu_fg"],
            activebackground="#635bdb",
            activeforeground="#ffffff",
            relief="flat"
        )


def toggle_word_wrap():
    global word_wrap

    word_wrap = not word_wrap

    if word_wrap:
        text_area.configure(wrap="word")
        horizontal_scrollbar.grid_remove()

    else:
        text_area.configure(wrap="none")
        horizontal_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew"
        )

    update_status()


# File operations

def new_file():
    global current_file, is_modified

    if not confirm_save():
        return

    text_area.delete("1.0", tk.END)
    text_area.edit_modified(False)

    current_file = None
    is_modified = False

    update_title()
    update_status()


def open_file():
    global current_file, is_modified

    if not confirm_save():
        return

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        text_area.delete("1.0", tk.END)
        text_area.insert("1.0", content)

        text_area.edit_modified(False)

        current_file = file_path
        is_modified = False

        update_title()
        update_status()

    except Exception as error:
        messagebox.showerror("Open Error", str(error))


def save_file():
    global is_modified

    if current_file:
        try:
            with open(current_file, "w", encoding="utf-8") as file:
                file.write(text_area.get("1.0", "end-1c"))

            is_modified = False

            text_area.edit_modified(False)

            update_title()

            return True

        except Exception as error:
            messagebox.showerror("Save Error", str(error))
            return False

    return save_as()


def save_as():
    global current_file, is_modified

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return False

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(text_area.get("1.0", "end-1c"))

        current_file = file_path
        is_modified = False

        text_area.edit_modified(False)

        update_title()

        return True

    except Exception as error:
        messagebox.showerror("Save Error", str(error))
        return False


def confirm_save():
    if not is_modified:
        return True

    answer = messagebox.askyesnocancel(
        "Python Notepad",
        "Do you want to save changes?"
    )

    if answer is None:
        return False

    if answer:
        return save_file()

    return True


def exit_app():
    if confirm_save():
        root.destroy()


# Editing operations

def select_all(event=None):
    text_area.tag_add("sel", "1.0", "end-1c")
    text_area.mark_set(tk.INSERT, "1.0")
    text_area.see(tk.INSERT)

    return "break"


def cut_text():
    text_area.event_generate("<<Cut>>")


def copy_text():
    text_area.event_generate("<<Copy>>")


def paste_text():
    text_area.event_generate("<<Paste>>")


def undo_text():
    try:
        text_area.edit_undo()
    except tk.TclError:
        pass


def redo_text():
    try:
        text_area.edit_redo()
    except tk.TclError:
        pass


# Help operations

def show_help():
    messagebox.showinfo(
        "Python Notepad Help",

        "PYTHON NOTEPAD USER GUIDE\n\n"

        "FILE MENU\n"
        "New - Create a new document\n"
        "Open - Open an existing document\n"
        "Save - Save your document\n"
        "Save As - Save with a new name\n\n"

        "EDIT MENU\n"
        "Undo - Reverse the last action\n"
        "Redo - Restore the last undone action\n"
        "Cut - Remove selected text\n"
        "Copy - Copy selected text\n"
        "Paste - Insert copied text\n"
        "Select All - Select all text\n\n"

        "FORMAT MENU\n"
        "Choose font and font size\n"
        "Apply bold and italic formatting\n\n"

        "VIEW MENU\n"
        "Enable or disable Word Wrap\n"
        "Switch between Light and Dark themes"
    )


def show_about():
    messagebox.showinfo(
        "About Python Notepad",

        "PYTHON NOTEPAD\n\n"

        "Version 4.0\n\n"

        "A desktop text editor developed using Python and Tkinter.\n\n"

        "Features include document management, "
        "text formatting, themes and keyboard shortcuts."
    )


# Main interface

text_frame = tk.Frame(root)

text_frame.pack(
    fill="both",
    expand=True
)


text_area = tk.Text(
    text_frame,
    font=base_font,
    undo=True,
    wrap="word",
    padx=10,
    pady=10,
    borderwidth=0,
    highlightthickness=0
)


vertical_scrollbar = tk.Scrollbar(
    text_frame,
    orient="vertical",
    command=text_area.yview
)


horizontal_scrollbar = tk.Scrollbar(
    text_frame,
    orient="horizontal",
    command=text_area.xview
)


text_area.configure(
    yscrollcommand=vertical_scrollbar.set,
    xscrollcommand=horizontal_scrollbar.set
)


text_area.grid(
    row=0,
    column=0,
    sticky="nsew"
)


vertical_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)


text_frame.grid_rowconfigure(0, weight=1)
text_frame.grid_columnconfigure(0, weight=1)

horizontal_scrollbar.grid_remove()


# Status bar

status_bar = tk.Label(
    root,
    text="Ln 1, Col 1 | Characters: 0",
    anchor="w",
    padx=10,
    pady=5,
    relief="sunken"
)

status_bar.pack(
    side="bottom",
    fill="x"
)


# Text event bindings

text_area.bind("<<Modified>>", on_text_modified)
text_area.bind("<KeyRelease>", update_status)
text_area.bind("<ButtonRelease-1>", update_status)


# Menu bar

menu_bar = tk.Menu(root)


# File menu

file_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

file_menu.add_command(
    label="New",
    command=new_file,
    accelerator="Ctrl+N"
)

file_menu.add_command(
    label="Open",
    command=open_file,
    accelerator="Ctrl+O"
)

file_menu.add_command(
    label="Save",
    command=save_file,
    accelerator="Ctrl+S"
)

file_menu.add_command(
    label="Save As",
    command=save_as,
    accelerator="Ctrl+Shift+S"
)

file_menu.add_separator()

file_menu.add_command(
    label="Exit",
    command=exit_app
)

menu_bar.add_cascade(
    label="File",
    menu=file_menu
)


# Edit menu

edit_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

edit_menu.add_command(
    label="Undo",
    command=undo_text,
    accelerator="Ctrl+Z"
)

edit_menu.add_command(
    label="Redo",
    command=redo_text,
    accelerator="Ctrl+Y"
)

edit_menu.add_separator()

edit_menu.add_command(
    label="Cut",
    command=cut_text,
    accelerator="Ctrl+X"
)

edit_menu.add_command(
    label="Copy",
    command=copy_text,
    accelerator="Ctrl+C"
)

edit_menu.add_command(
    label="Paste",
    command=paste_text,
    accelerator="Ctrl+V"
)

edit_menu.add_separator()

edit_menu.add_command(
    label="Select All",
    command=select_all,
    accelerator="Ctrl+A"
)

menu_bar.add_cascade(
    label="Edit",
    menu=edit_menu
)


# Format menu

format_menu = tk.Menu(
    menu_bar,
    tearoff=0
)


font_menu = tk.Menu(
    format_menu,
    tearoff=0
)


available_fonts = [
    "Arial",
    "Times New Roman",
    "Courier New",
    "Verdana",
    "Georgia",
    "Comic Sans MS"
]


for font_name in available_fonts:
    font_menu.add_command(
        label=font_name,
        command=lambda f=font_name: change_font(f)
    )


format_menu.add_cascade(
    label="Font Family",
    menu=font_menu
)


size_menu = tk.Menu(
    format_menu,
    tearoff=0
)


for size in [8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40]:
    size_menu.add_command(
        label=str(size),
        command=lambda s=size: set_font_size(s)
    )


format_menu.add_cascade(
    label="Font Size",
    menu=size_menu
)


format_menu.add_separator()

format_menu.add_command(
    label="Increase Font Size",
    command=increase_font
)

format_menu.add_command(
    label="Decrease Font Size",
    command=decrease_font
)

format_menu.add_command(
    label="Reset Font Size",
    command=reset_font
)

format_menu.add_separator()

format_menu.add_command(
    label="Bold",
    command=toggle_bold
)

format_menu.add_command(
    label="Italic",
    command=toggle_italic
)


menu_bar.add_cascade(
    label="Format",
    menu=format_menu
)


# View menu

view_menu = tk.Menu(
    menu_bar,
    tearoff=0
)


view_menu.add_command(
    label="Toggle Word Wrap",
    command=toggle_word_wrap
)


theme_menu = tk.Menu(
    view_menu,
    tearoff=0
)


theme_menu.add_command(
    label="Light Theme",
    command=lambda: apply_theme("Light")
)

theme_menu.add_command(
    label="Dark Theme",
    command=lambda: apply_theme("Dark")
)


view_menu.add_cascade(
    label="Themes",
    menu=theme_menu
)


menu_bar.add_cascade(
    label="View",
    menu=view_menu
)


# Help menu

help_menu = tk.Menu(
    menu_bar,
    tearoff=0
)


help_menu.add_command(
    label="View Help",
    command=show_help
)


help_menu.add_command(
    label="About Notepad",
    command=show_about
)


menu_bar.add_cascade(
    label="Help",
    menu=help_menu
)


root.config(menu=menu_bar)


# Keyboard shortcuts

root.bind("<Control-n>", lambda event: (new_file(), "break")[1])
root.bind("<Control-o>", lambda event: (open_file(), "break")[1])
root.bind("<Control-s>", lambda event: (save_file(), "break")[1])
root.bind("<Control-Shift-S>", lambda event: (save_as(), "break")[1])
root.bind("<Control-z>", lambda event: (undo_text(), "break")[1])
root.bind("<Control-y>", lambda event: (redo_text(), "break")[1])
root.bind("<Control-a>", select_all)


# Window close event

root.protocol(
    "WM_DELETE_WINDOW",
    exit_app
)


# Initial settings

update_formatting_fonts()
apply_theme("Light")
update_status()

root.mainloop()