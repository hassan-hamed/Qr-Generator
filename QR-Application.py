"""
QR-Code Application (enhanced)
------------------------------
A Tkinter desktop app that builds a QR code from a Name / Department /
Level / ID and saves it as a PNG.

Enhancements over the original version:
  1. FIXED BUG: the "Path" field was never actually used when saving —
     the file was always dropped in the current working directory.
     It now saves to <path>/<filename>.png when a path is chosen.
  2. Live QR preview inside the window before you save, so you can
     check the result first.
  3. Uses ttk widgets + grid layout instead of place(), so the window
     resizes/scales properly and looks more modern.
  4. Graceful handling of a missing logo image (no crash if
     'QRlogo.png' isn't next to the script).
  5. Clear / Reset button, Enter-key-to-generate, and a live ID-only
     numeric filter (blocks non-digits as you type instead of only
     scolding you after the fact).
  6. Choice of QR error-correction level and box size.
  7. Duplicate-filename protection (asks before overwriting).
  8. Status bar instead of a wall of popup boxes for minor issues.

Dependencies:
    pip install qrcode[pil] pillow
"""

from tkinter import *
from tkinter import ttk, messagebox, filedialog
import os
import re

try:
    import qrcode
except ImportError:
    raise SystemExit(
        "Missing dependency 'qrcode'. Install it with:\n"
        "    pip install qrcode[pil] pillow"
    )

try:
    from PIL import Image, ImageTk
except ImportError:
    raise SystemExit(
        "Missing dependency 'Pillow'. Install it with:\n"
        "    pip install pillow"
    )

# ---------------------------------------------------------------------------
# Window setup
# ---------------------------------------------------------------------------

QR = Tk()
QR.title("QR-Code Application")
QR.geometry("560x760+450+100")
QR.minsize(900, 900)
QR.resizable(True, True)
QR.configure(bg="#eaf4fb")

STYLE_BG = "#eaf4fb"
ACCENT = "#1f6fb2"

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background=STYLE_BG, font=("Segoe UI", 11))
style.configure("Header.TLabel", background=STYLE_BG, font=("Segoe UI", 16, "bold"), foreground=ACCENT)
style.configure("TEntry", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
style.configure("Status.TLabel", background="#dceafc", font=("Segoe UI", 9), foreground="#333")

# ---------------------------------------------------------------------------
# Header / logo (degrades gracefully if the image file is missing)
# ---------------------------------------------------------------------------

header_frame = Frame(QR, bg=STYLE_BG)
header_frame.pack(fill=X, pady=(10, 5))

logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "QRlogo.png")
if os.path.exists(logo_path):
    photo = PhotoImage(file=logo_path)
    Label(header_frame, image=photo, bg=STYLE_BG).pack()
else:
    ttk.Label(header_frame, text="QR-Code Application", style="Header.TLabel").pack(pady=20)

# ---------------------------------------------------------------------------
# Form fields
# ---------------------------------------------------------------------------

form = Frame(QR, bg=STYLE_BG)
form.pack(pady=10, padx=30, fill=X)

entries = {}


def add_field(row, label_text, width=28):
    ttk.Label(form, text=label_text).grid(row=row, column=0, sticky=W, pady=8)
    e = ttk.Entry(form, width=width)
    e.grid(row=row, column=1, sticky=W, pady=8, padx=(10, 0))
    return e


entries["name"] = add_field(0, "Name :")
entries["department"] = add_field(1, "Department :")
entries["level"] = add_field(2, "Level :")
entries["id"] = add_field(3, "ID :")
entries["save_name"] = add_field(4, "Save file name :")
entries["path"] = add_field(5, "Path :")

# --- ID field: only allow digits as you type (instead of erroring after) ---


def _only_digits(new_value):
    return new_value == "" or new_value.isdigit()


vcmd = (QR.register(_only_digits), "%P")
entries["id"].configure(validate="key", validatecommand=vcmd)

# --- Browse button for the path field ---


def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        entries["path"].delete(0, END)
        entries["path"].insert(0, folder_selected)


ttk.Button(form, text="Browse…", command=browse_folder).grid(row=5, column=2, padx=(8, 0))

# --- QR options: error correction + box size ---

options_frame = Frame(form, bg=STYLE_BG)
options_frame.grid(row=6, column=0, columnspan=3, sticky=W, pady=(10, 0))

ttk.Label(options_frame, text="Error correction:").grid(row=0, column=0, sticky=W)
ec_var = StringVar(value="M (15%)")
ec_map = {
    "L (7%)": qrcode.constants.ERROR_CORRECT_L,
    "M (15%)": qrcode.constants.ERROR_CORRECT_M,
    "Q (25%)": qrcode.constants.ERROR_CORRECT_Q,
    "H (30%)": qrcode.constants.ERROR_CORRECT_H,
}
ec_combo = ttk.Combobox(options_frame, textvariable=ec_var, values=list(ec_map.keys()),
                        state="readonly", width=10)
ec_combo.grid(row=0, column=1, padx=(8, 20))

ttk.Label(options_frame, text="Box size:").grid(row=0, column=2, sticky=W)
box_var = IntVar(value=10)
ttk.Spinbox(options_frame, from_=4, to=20, textvariable=box_var, width=5).grid(row=0, column=3, padx=(8, 0))

# ---------------------------------------------------------------------------
# Preview canvas
# ---------------------------------------------------------------------------

preview_frame = Frame(QR, bg="white", bd=1, relief=SOLID)
preview_frame.pack(pady=10)
preview_label = Label(preview_frame, text="QR preview will appear here", width=32, height=8, bg="white", fg="#999")
preview_label.pack()

_current_preview_img = None  # keep a reference so it isn't garbage-collected


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def has_special_characters(input_string):
    return bool(re.search(r"[^a-zA-Z0-9\s]", input_string))


def set_status(text, is_error=False):
    status_var.set(text)
    status_label.configure(foreground="#b00020" if is_error else "#1a7a1a")


def gather_and_validate():
    nm = entries["name"].get().strip()
    de = entries["department"].get().strip()
    le = entries["level"].get().strip()
    id_input = entries["id"].get().strip()

    if not nm:
        messagebox.showerror("Error", "Please fill the name.")
        return None
    if has_special_characters(nm):
        messagebox.showerror("Error", "Name contains special characters.")
        return None
    if not de:
        messagebox.showerror("Error", "Please fill the Department.")
        return None
    if not le:
        messagebox.showerror("Error", "Please fill the level.")
        return None
    if not id_input or not id_input.isdigit():
        messagebox.showerror("Error", "Please fill a valid numeric ID.")
        return None

    return f"{nm} - {de} - {le} - {id_input}"


# ---------------------------------------------------------------------------
# Core actions
# ---------------------------------------------------------------------------

def build_qr_image(data):
    qr = qrcode.QRCode(
        error_correction=ec_map[ec_var.get()],
        box_size=box_var.get(),
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white")


def preview_qr_code():
    global _current_preview_img
    data = gather_and_validate()
    if data is None:
        return
    img = build_qr_image(data).convert("RGB")
    thumb = img.copy()
    thumb.thumbnail((260, 260))
    _current_preview_img = ImageTk.PhotoImage(thumb)
    preview_label.configure(image=_current_preview_img, text="", width=260, height=260)
    set_status("Preview updated. Fill the file name and click Save when ready.")


def resolve_save_path():
    """Fixes the original bug: actually uses the chosen folder."""
    namefile = entries["save_name"].get().strip()
    folder = entries["path"].get().strip()
    if not namefile:
        return None
    if not namefile.lower().endswith(".png"):
        namefile += ".png"
    if folder:
        if not os.path.isdir(folder):
            messagebox.showerror("Error", f"The selected path doesn't exist:\n{folder}")
            return None
        return os.path.join(folder, namefile)
    return namefile


def save_qr_code():
    data = gather_and_validate()
    if data is None:
        return

    if not entries["save_name"].get().strip():
        messagebox.showerror("Error", "Please fill the file name.")
        return

    full_path = resolve_save_path()
    if full_path is None:
        return

    if os.path.exists(full_path):
        if not messagebox.askyesno("File exists", f"'{os.path.basename(full_path)}' already exists. Overwrite?"):
            return

    img = build_qr_image(data)
    img.save(full_path)

    global _current_preview_img
    thumb = img.convert("RGB").copy()
    thumb.thumbnail((260, 260))
    _current_preview_img = ImageTk.PhotoImage(thumb)
    preview_label.configure(image=_current_preview_img, text="", width=260, height=260)

    set_status(f"Saved: {full_path}")
    messagebox.showinfo("Saved", f"QR code saved to:\n{full_path}")


def clear_fields():
    global _current_preview_img
    for e in entries.values():
        e.delete(0, END)
    _current_preview_img = None
    preview_label.configure(image="", text="QR preview will appear here", width=30, height=12)
    set_status("Fields cleared.")


# ---------------------------------------------------------------------------
# Buttons + status bar
# ---------------------------------------------------------------------------

button_frame = Frame(QR, bg=STYLE_BG)
button_frame.pack(pady=(0, 10))

ttk.Button(button_frame, text="Preview 🔍", command=preview_qr_code).grid(row=0, column=0, padx=6)
ttk.Button(button_frame, text="Save ✅", command=save_qr_code).grid(row=0, column=1, padx=6)
ttk.Button(button_frame, text="Clear 🧹", command=clear_fields).grid(row=0, column=2, padx=6)

status_var = StringVar(value="Fill in the fields, then Preview or Save.")
status_label = ttk.Label(QR, textvariable=status_var, style="Status.TLabel", anchor=W)
status_label.pack(fill=X, side=BOTTOM, ipady=4)

# Enter key anywhere in the form triggers a preview
QR.bind("<Return>", lambda e: preview_qr_code())

QR.mainloop()