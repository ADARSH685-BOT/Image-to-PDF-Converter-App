# pip install pillow pypdf tkinterdnd2

import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk
from pypdf import PdfWriter
import threading

class ImageToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Image to PDF Converter")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)
        
        self.image_paths = []
        self.thumbnails = []
        
        self.setup_styles()
        self.setup_ui()
        self.bind_shortcuts()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Dark Theme Palette
        bg_color = "#1e1e1e"
        fg_color = "#ffffff"
        accent_color = "#007acc"
        hover_color = "#1c97ea"
        
        self.root.configure(bg=bg_color)
        
        self.style.configure("TFrame", background=bg_color)
        self.style.configure("TLabel", background=bg_color, foreground=fg_color, font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"))
        
        self.style.configure("Accent.TButton", 
                             foreground=fg_color, 
                             background=accent_color, 
                             font=("Segoe UI", 10, "bold"),
                             borderwidth=0)
        self.style.map("Accent.TButton", background=[("active", hover_color)])
        
        self.style.configure("TButton", font=("Segoe UI", 10))
        
        # Progressbar style
        self.style.configure("TProgressbar", thickness=10)

    def setup_ui(self):
        # Main Container
        self.main_frame = ttk.Frame(self.root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(header_frame, text="Image to PDF Converter", style="Header.TLabel").pack(side=tk.LEFT)
        
        # Drag and Drop Area
        self.drop_frame = tk.Frame(self.main_frame, 
                                   bg="#2d2d2d", 
                                   highlightthickness=2, 
                                   highlightbackground="#3d3d3d",
                                   relief="flat")
        self.drop_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        self.drop_label = tk.Label(self.drop_frame, 
                                   text="Drag & Drop Images Here or Click Browse", 
                                   bg="#2d2d2d", 
                                   fg="#888888",
                                   font=("Segoe UI", 12))
        self.drop_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # DND Support
        self.drop_frame.drop_target_register(DND_FILES)
        self.drop_frame.dnd_bind('<<Drop>>', self.handle_drop)
        
        # Scrollable Preview Area (Initially hidden, shown when files added)
        self.preview_container = ttk.Frame(self.main_frame)
        # We will pack/unpack this as needed
        
        self.canvas = tk.Canvas(self.preview_container, bg="#1e1e1e", highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.preview_container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#1e1e1e")
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Bottom Controls
        controls_frame = ttk.Frame(self.main_frame)
        controls_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=(10, 0))
        
        # Progress Bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(controls_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill=tk.X, pady=(0, 10))
        
        buttons_frame = ttk.Frame(controls_frame)
        buttons_frame.pack(fill=tk.X)
        
        ttk.Button(buttons_frame, text="Browse Files", command=self.browse_files).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Clear All", command=self.clear_all).pack(side=tk.LEFT)
        
        self.convert_btn = ttk.Button(buttons_frame, text="Convert to PDF", style="Accent.TButton", command=self.start_conversion)
        self.convert_btn.pack(side=tk.RIGHT)
        
        self.status_label = ttk.Label(buttons_frame, text="")
        self.status_label.pack(side=tk.RIGHT, padx=20)

    def bind_shortcuts(self):
        self.root.bind("<Control-o>", lambda e: self.browse_files())
        self.root.bind("<Control-Return>", lambda e: self.start_conversion())
        # Mouse wheel scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def handle_drop(self, event):
        files = self.root.tk.splitlist(event.data)
        valid_extensions = ('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.gif')
        new_files = [f for f in files if f.lower().endswith(valid_extensions)]
        
        if new_files:
            self.image_paths.extend(new_files)
            self.update_ui_state()
            self.refresh_preview()

    def browse_files(self):
        files = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[("Image Files", "*.jpg *.jpeg *.png *.webp *.bmp *.gif")]
        )
        if files:
            self.image_paths.extend(files)
            self.update_ui_state()
            self.refresh_preview()

    def update_ui_state(self):
        if self.image_paths:
            self.drop_frame.pack_forget()
            self.preview_container.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        else:
            self.preview_container.pack_forget()
            self.drop_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

    def refresh_preview(self):
        # Clear current previews
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        self.thumbnails = []
        
        for index, path in enumerate(self.image_paths):
            item_frame = tk.Frame(self.scrollable_frame, bg="#2d2d2d", pady=5, padx=10)
            item_frame.pack(fill=tk.X, pady=2, padx=5)
            
            # Thumbnail
            try:
                img = Image.open(path)
                img.thumbnail((80, 80))
                photo = ImageTk.PhotoImage(img)
                self.thumbnails.append(photo) # Keep reference
                
                thumb_label = tk.Label(item_frame, image=photo, bg="#2d2d2d")
                thumb_label.pack(side=tk.LEFT, padx=(0, 15))
            except Exception as e:
                ttk.Label(item_frame, text="Error loading image", foreground="red").pack(side=tk.LEFT)
            
            # Filename
            filename = os.path.basename(path)
            ttk.Label(item_frame, text=filename, background="#2d2d2d").pack(side=tk.LEFT)
            
            # Actions Frame
            actions_frame = tk.Frame(item_frame, bg="#2d2d2d")
            actions_frame.pack(side=tk.RIGHT)
            
            ttk.Button(actions_frame, text="↑", width=3, command=lambda i=index: self.move_up(i)).pack(side=tk.LEFT, padx=2)
            ttk.Button(actions_frame, text="↓", width=3, command=lambda i=index: self.move_down(i)).pack(side=tk.LEFT, padx=2)
            ttk.Button(actions_frame, text="✕", width=3, command=lambda i=index: self.remove_image(i)).pack(side=tk.LEFT, padx=(10, 0))

    def move_up(self, index):
        if index > 0:
            self.image_paths[index], self.image_paths[index-1] = self.image_paths[index-1], self.image_paths[index]
            self.refresh_preview()

    def move_down(self, index):
        if index < len(self.image_paths) - 1:
            self.image_paths[index], self.image_paths[index+1] = self.image_paths[index+1], self.image_paths[index]
            self.refresh_preview()

    def remove_image(self, index):
        self.image_paths.pop(index)
        self.update_ui_state()
        self.refresh_preview()

    def clear_all(self):
        if messagebox.askyesno("Clear All", "Are you sure you want to clear all images?"):
            self.image_paths = []
            self.update_ui_state()
            self.refresh_preview()

    def start_conversion(self):
        if not self.image_paths:
            messagebox.showwarning("No Images", "Please add some images first.")
            return
            
        output_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="Save PDF As"
        )
        
        if not output_path:
            return
            
        self.convert_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Converting...")
        self.progress_var.set(0)
        
        # Run conversion in a separate thread to keep UI responsive
        threading.Thread(target=self.convert_process, args=(output_path,), daemon=True).start()

    def convert_process(self, output_path):
        try:
            writer = PdfWriter()
            total = len(self.image_paths)
            
            for i, img_path in enumerate(self.image_paths):
                # Update progress
                progress = ((i) / total) * 100
                self.root.after(0, lambda p=progress: self.progress_var.set(p))
                
                # Open image and convert to RGB (PDF requirement)
                img = Image.open(img_path)
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Save as temporary PDF page
                temp_pdf = f"temp_{i}.pdf"
                img.save(temp_pdf, "PDF", resolution=100.0)
                
                # Append to main PDF
                writer.append(temp_pdf)
                
                # Remove temp file
                os.remove(temp_pdf)
                
            with open(output_path, "wb") as f:
                writer.write(f)
            
            self.root.after(0, self.conversion_complete, True, output_path)
        except Exception as e:
            self.root.after(0, self.conversion_complete, False, str(e))

    def conversion_complete(self, success, message):
        self.convert_btn.config(state=tk.NORMAL)
        self.progress_var.set(100)
        
        if success:
            self.status_label.config(text="Success!")
            messagebox.showinfo("Success", f"PDF created successfully at:\n{message}")
        else:
            self.status_label.config(text="Error")
            messagebox.showerror("Error", f"An error occurred during conversion:\n{message}")

if __name__ == "__main__":
    try:
        root = TkinterDnD.Tk()
    except Exception:
        # Fallback if tkinterdnd2 is not properly installed
        root = tk.Tk()
        messagebox.showwarning("DnD Warning", "tkinterdnd2 not found. Drag and drop will not be available.")
        
    app = ImageToPDFConverter(root)
    root.mainloop()
