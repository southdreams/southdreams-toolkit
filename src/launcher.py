#!/usr/bin/env python3
"""
====================================================
  SOUTHDREAMS TOOLKIT — Main Launcher
  by SouthDreams | Dirty Road Creations
  github.com/southdreams
====================================================
  The main hub. Launch any SouthDreams tool from
  one window.
====================================================
"""

import tkinter as tk
from tkinter import font as tkfont
import subprocess
import sys
import os

# ── COLORS — SouthDreams brand palette ──────────────
BG          = "#0d0d0d"   # Almost black background
CARD_BG     = "#1a1a1a"   # Slightly lighter card background
ACCENT      = "#c8a951"   # Dirty gold / amber
ACCENT_DIM  = "#8a7235"   # Dimmed gold for hover
TEXT        = "#f0f0f0"   # Off white text
TEXT_DIM    = "#888888"   # Dimmed gray text
DANGER      = "#c0392b"   # Red for warnings
SUCCESS     = "#27ae60"   # Green for success
BORDER      = "#2a2a2a"   # Subtle border color


class SouthDreamsLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("SouthDreams Toolkit")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        # Center the window on screen
        self.root.update_idletasks()
        w, h = 520, 580
        x = (self.root.winfo_screenwidth()  // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

        self.build_ui()

    def build_ui(self):
        # ── HEADER ───────────────────────────────────
        header = tk.Frame(self.root, bg=BG, pady=24)
        header.pack(fill="x")

        tk.Label(
            header,
            text="SOUTHDREAMS",
            bg=BG, fg=ACCENT,
            font=("Courier New", 22, "bold"),
            letterSpacing=8
        ).pack()

        tk.Label(
            header,
            text="TOOLKIT",
            bg=BG, fg=TEXT,
            font=("Courier New", 11),
        ).pack()

        # Divider line
        tk.Frame(self.root, bg=ACCENT, height=1).pack(fill="x", padx=30)

        tk.Label(
            self.root,
            text="by Dirty Road Creations  |  github.com/southdreams",
            bg=BG, fg=TEXT_DIM,
            font=("Courier New", 8),
            pady=8
        ).pack()

        # ── TOOL CARDS ───────────────────────────────
        tools_frame = tk.Frame(self.root, bg=BG, padx=30)
        tools_frame.pack(fill="both", expand=True, pady=10)

        self.make_tool_card(
            tools_frame,
            icon="🗑️",
            title="DIRTY ROAD DEDUPER",
            version="v1.0",
            desc="Find and delete duplicate files.\nScans any folder. Safe preview mode.",
            command=self.launch_deduper
        )

        self.make_tool_card(
            tools_frame,
            icon="📷",
            title="PHOTO SORTER",
            version="v2.0",
            desc="Sort photos by Year / Month / Type.\nEXIF dates, RAW support, duplicate detection.",
            command=self.launch_photo_sorter
        )

        # ── FOOTER ───────────────────────────────────
        tk.Frame(self.root, bg=ACCENT, height=1).pack(fill="x", padx=30)

        footer = tk.Frame(self.root, bg=BG, pady=14)
        footer.pack(fill="x")

        tk.Label(
            footer,
            text="Built dirty. Works clean.",
            bg=BG, fg=TEXT_DIM,
            font=("Courier New", 8, "italic")
        ).pack()

        tk.Label(
            footer,
            text="We help the ones the world tries to forget.",
            bg=BG, fg=TEXT_DIM,
            font=("Courier New", 8)
        ).pack()

    def make_tool_card(self, parent, icon, title, version, desc, command):
        """Build a clickable tool card."""

        card = tk.Frame(
            parent,
            bg=CARD_BG,
            bd=0,
            pady=18,
            padx=20,
            highlightthickness=1,
            highlightbackground=BORDER,
            cursor="hand2"
        )
        card.pack(fill="x", pady=10)

        # Top row — icon, title, version
        top = tk.Frame(card, bg=CARD_BG)
        top.pack(fill="x")

        tk.Label(
            top,
            text=icon,
            bg=CARD_BG,
            font=("Courier New", 20)
        ).pack(side="left", padx=(0, 10))

        title_frame = tk.Frame(top, bg=CARD_BG)
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text=title,
            bg=CARD_BG, fg=ACCENT,
            font=("Courier New", 12, "bold"),
            anchor="w"
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text=version,
            bg=CARD_BG, fg=TEXT_DIM,
            font=("Courier New", 8),
            anchor="w"
        ).pack(anchor="w")

        # Description
        tk.Label(
            card,
            text=desc,
            bg=CARD_BG, fg=TEXT,
            font=("Courier New", 9),
            justify="left",
            anchor="w",
            pady=8
        ).pack(fill="x")

        # Launch button
        btn = tk.Button(
            card,
            text="▶  LAUNCH",
            bg=ACCENT, fg=BG,
            font=("Courier New", 10, "bold"),
            relief="flat",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2",
            activebackground=ACCENT_DIM,
            activeforeground=BG,
            command=command
        )
        btn.pack(anchor="e", pady=(4, 0))

        # Hover effects on the whole card
        def on_enter(e):
            card.config(highlightbackground=ACCENT)
        def on_leave(e):
            card.config(highlightbackground=BORDER)

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        for child in card.winfo_children():
            child.bind("<Enter>", on_enter)
            child.bind("<Leave>", on_leave)

    def launch_deduper(self):
        """Open the Deduper tool window."""
        DeduperWindow(tk.Toplevel(self.root))

    def launch_photo_sorter(self):
        """Open the Photo Sorter tool window."""
        PhotoSorterWindow(tk.Toplevel(self.root))


# ══════════════════════════════════════════════════════
#   DEDUPER WINDOW
# ══════════════════════════════════════════════════════

class DeduperWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Dirty Road Deduper v1.0")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        w, h = 560, 500
        x = (self.root.winfo_screenwidth()  // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

        self.folder_var  = tk.StringVar()
        self.mode_var    = tk.StringVar(value="preview")
        self.recurse_var = tk.BooleanVar(value=True)

        self.build_ui()

    def build_ui(self):
        # Header
        tk.Frame(self.root, bg=BG, pady=16).pack()
        tk.Label(self.root, text="🗑️  DIRTY ROAD DEDUPER", bg=BG, fg=ACCENT,
                 font=("Courier New", 14, "bold")).pack()
        tk.Label(self.root, text="Find and delete duplicate files", bg=BG, fg=TEXT_DIM,
                 font=("Courier New", 9)).pack()
        tk.Frame(self.root, bg=ACCENT, height=1).pack(fill="x", padx=30, pady=12)

        form = tk.Frame(self.root, bg=BG, padx=36)
        form.pack(fill="x")

        # Folder picker
        self.make_label(form, "FOLDER TO SCAN")
        row = tk.Frame(form, bg=BG)
        row.pack(fill="x", pady=(4, 14))

        tk.Entry(row, textvariable=self.folder_var, bg=CARD_BG, fg=TEXT,
                 font=("Courier New", 10), relief="flat", bd=0,
                 insertbackground=ACCENT, highlightthickness=1,
                 highlightbackground=BORDER, highlightcolor=ACCENT
                 ).pack(side="left", fill="x", expand=True, ipady=8, padx=(0,8))

        tk.Button(row, text="Browse", bg=CARD_BG, fg=ACCENT,
                  font=("Courier New", 9), relief="flat", padx=12, pady=6,
                  cursor="hand2", activebackground=BORDER,
                  command=self.browse_folder).pack(side="right")

        # Mode
        self.make_label(form, "MODE")
        mode_row = tk.Frame(form, bg=BG)
        mode_row.pack(fill="x", pady=(4, 14))

        for text, value in [("Preview (safe)", "preview"), ("Delete duplicates", "delete")]:
            tk.Radiobutton(mode_row, text=text, variable=self.mode_var, value=value,
                           bg=BG, fg=TEXT, selectcolor=BG, activebackground=BG,
                           font=("Courier New", 9), cursor="hand2",
                           ).pack(side="left", padx=(0, 20))

        # Recurse option
        tk.Checkbutton(form, text="Include subfolders", variable=self.recurse_var,
                       bg=BG, fg=TEXT, selectcolor=BG, activebackground=BG,
                       font=("Courier New", 9), cursor="hand2").pack(anchor="w", pady=(0,14))

        # Run button
        tk.Button(form, text="▶  RUN DEDUPER", bg=ACCENT, fg=BG,
                  font=("Courier New", 11, "bold"), relief="flat",
                  padx=20, pady=10, cursor="hand2",
                  activebackground=ACCENT_DIM,
                  command=self.run).pack(fill="x", pady=(4, 16))

        # Output log
        self.make_label(form, "OUTPUT")
        self.log = tk.Text(form, bg=CARD_BG, fg=TEXT, font=("Courier New", 9),
                           height=8, relief="flat", bd=0, state="disabled",
                           highlightthickness=1, highlightbackground=BORDER,
                           wrap="word", pady=8, padx=8)
        self.log.pack(fill="x")

    def make_label(self, parent, text):
        tk.Label(parent, text=text, bg=BG, fg=TEXT_DIM,
                 font=("Courier New", 8), anchor="w").pack(fill="x")

    def browse_folder(self):
        from tkinter import filedialog
        folder = filedialog.askdirectory(title="Select folder to scan")
        if folder:
            self.folder_var.set(folder)

    def log_write(self, text):
        self.log.config(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def run(self):
        folder = self.folder_var.get().strip()
        if not folder:
            self.log_write("⚠️  Please select a folder first.")
            return

        self.log.config(state="normal")
        self.log.delete("1.0", "end")
        self.log.config(state="disabled")
        self.log_write(f"Scanning: {folder}\n")

        # Build the command
        script = os.path.join(os.path.dirname(__file__), "deduper.py")
        cmd = [sys.executable, script, folder]
        if self.mode_var.get() == "delete":
            cmd.append("--confirm")
        if not self.recurse_var.get():
            cmd.append("--no-recursive")

        self.root.after(100, lambda: self.run_script(cmd))

    def run_script(self, cmd):
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            output = result.stdout + result.stderr
            for line in output.splitlines():
                if line.strip():
                    self.log_write(line)
        except FileNotFoundError:
            self.log_write("❌ ERROR: deduper.py not found in the same folder.")
        except subprocess.TimeoutExpired:
            self.log_write("⚠️  Scan timed out. Try a smaller folder.")
        except Exception as e:
            self.log_write(f"❌ ERROR: {e}")


# ══════════════════════════════════════════════════════
#   PHOTO SORTER WINDOW
# ══════════════════════════════════════════════════════

class PhotoSorterWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("SouthDreams Photo Sorter v2.0")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        w, h = 560, 560
        x = (self.root.winfo_screenwidth()  // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

        self.source_var  = tk.StringVar()
        self.dest_var    = tk.StringVar()
        self.mode_var    = tk.StringVar(value="preview")
        self.rename_var  = tk.BooleanVar(value=True)

        self.build_ui()

    def build_ui(self):
        tk.Frame(self.root, bg=BG, pady=16).pack()
        tk.Label(self.root, text="📷  PHOTO SORTER", bg=BG, fg=ACCENT,
                 font=("Courier New", 14, "bold")).pack()
        tk.Label(self.root, text="Sort photos by Year / Month / Type", bg=BG, fg=TEXT_DIM,
                 font=("Courier New", 9)).pack()
        tk.Frame(self.root, bg=ACCENT, height=1).pack(fill="x", padx=30, pady=12)

        form = tk.Frame(self.root, bg=BG, padx=36)
        form.pack(fill="x")

        # Source folder
        self.make_label(form, "UNSORTED PHOTOS FOLDER")
        self.make_folder_row(form, self.source_var)

        # Destination folder
        self.make_label(form, "DESTINATION FOLDER")
        self.make_folder_row(form, self.dest_var)

        # Mode
        self.make_label(form, "MODE")
        mode_row = tk.Frame(form, bg=BG)
        mode_row.pack(fill="x", pady=(4, 14))
        for text, value in [("Preview (safe)", "preview"), ("Sort files", "sort")]:
            tk.Radiobutton(mode_row, text=text, variable=self.mode_var, value=value,
                           bg=BG, fg=TEXT, selectcolor=BG, activebackground=BG,
                           font=("Courier New", 9), cursor="hand2").pack(side="left", padx=(0,20))

        # Rename option
        tk.Checkbutton(form, text="Rename files to their date (2024-03-15_photo.jpg)",
                       variable=self.rename_var, bg=BG, fg=TEXT,
                       selectcolor=BG, activebackground=BG,
                       font=("Courier New", 9), cursor="hand2").pack(anchor="w", pady=(0,14))

        # Run button
        tk.Button(form, text="▶  RUN PHOTO SORTER", bg=ACCENT, fg=BG,
                  font=("Courier New", 11, "bold"), relief="flat",
                  padx=20, pady=10, cursor="hand2",
                  activebackground=ACCENT_DIM,
                  command=self.run).pack(fill="x", pady=(4, 16))

        # Output log
        self.make_label(form, "OUTPUT")
        self.log = tk.Text(form, bg=CARD_BG, fg=TEXT, font=("Courier New", 9),
                           height=8, relief="flat", bd=0, state="disabled",
                           highlightthickness=1, highlightbackground=BORDER,
                           wrap="word", pady=8, padx=8)
        self.log.pack(fill="x")

    def make_label(self, parent, text):
        tk.Label(parent, text=text, bg=BG, fg=TEXT_DIM,
                 font=("Courier New", 8), anchor="w").pack(fill="x")

    def make_folder_row(self, parent, var):
        row = tk.Frame(parent, bg=BG)
        row.pack(fill="x", pady=(4, 14))
        tk.Entry(row, textvariable=var, bg=CARD_BG, fg=TEXT,
                 font=("Courier New", 10), relief="flat", bd=0,
                 insertbackground=ACCENT, highlightthickness=1,
                 highlightbackground=BORDER, highlightcolor=ACCENT
                 ).pack(side="left", fill="x", expand=True, ipady=8, padx=(0,8))
        tk.Button(row, text="Browse", bg=CARD_BG, fg=ACCENT,
                  font=("Courier New", 9), relief="flat", padx=12, pady=6,
                  cursor="hand2", activebackground=BORDER,
                  command=lambda: self.browse(var)).pack(side="right")

    def browse(self, var):
        from tkinter import filedialog
        folder = filedialog.askdirectory()
        if folder:
            var.set(folder)

    def log_write(self, text):
        self.log.config(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def run(self):
        source = self.source_var.get().strip()
        dest   = self.dest_var.get().strip()

        if not source or not dest:
            self.log_write("⚠️  Please select both folders first.")
            return

        self.log.config(state="normal")
        self.log.delete("1.0", "end")
        self.log.config(state="disabled")
        self.log_write(f"Source:      {source}")
        self.log_write(f"Destination: {dest}\n")

        script = os.path.join(os.path.dirname(__file__), "photo_sorter.py")
        cmd = [sys.executable, script, source, dest]
        if self.mode_var.get() == "sort":
            cmd.append("--confirm")
        if not self.rename_var.get():
            cmd.append("--no-rename")

        self.root.after(100, lambda: self.run_script(cmd))

    def run_script(self, cmd):
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            output = result.stdout + result.stderr
            for line in output.splitlines():
                if line.strip():
                    self.log_write(line)
        except FileNotFoundError:
            self.log_write("❌ ERROR: photo_sorter.py not found in the same folder.")
        except subprocess.TimeoutExpired:
            self.log_write("⚠️  Timed out. Try a smaller folder.")
        except Exception as e:
            self.log_write(f"❌ ERROR: {e}")


# ── MAIN ─────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app  = SouthDreamsLauncher(root)
    root.mainloop()
