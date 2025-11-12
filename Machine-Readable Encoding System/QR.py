import tkinter as tk
from tkinter import ttk, filedialog, colorchooser, messagebox
from PIL import Image, ImageTk
import qrcode
import os

class QRCodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator")
        self.root.geometry("550x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#f3f6f9")

        # Variables
        self.data_var = tk.StringVar()
        self.fill_color = "#000000"
        self.bg_color = "#ffffff"
        self.error_level = tk.StringVar(value="H")
        self.qr_image = None
        self.logo_path = None

        self.create_ui()

    # ---------- UI Design ----------
    def create_ui(self):
        title = tk.Label(self.root, text="QR Code Generator", font=("Segoe UI", 20, "bold"), bg="#f3f6f9", fg="#2b2d42")
        title.pack(pady=15)

        # Data entry frame
        frame = tk.Frame(self.root, bg="#ffffff", bd=2, relief="groove")
        frame.pack(padx=20, pady=10, fill="x")

        tk.Label(frame, text="Enter Text / URL:", font=("Segoe UI", 11, "bold"), bg="#ffffff").pack(pady=5)
        self.data_entry = tk.Entry(frame, textvariable=self.data_var, font=("Segoe UI", 11), width=45)
        self.data_entry.pack(padx=10, pady=8)

        # Options
        options_frame = tk.LabelFrame(self.root, text="Options", bg="#f3f6f9", font=("Segoe UI", 10, "bold"), fg="#333")
        options_frame.pack(padx=20, pady=10, fill="x")

        # Error correction dropdown
        tk.Label(options_frame, text="Error Correction:", bg="#f3f6f9").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        ttk.Combobox(options_frame, textvariable=self.error_level, values=["L", "M", "Q", "H"], width=10, state="readonly").grid(row=0, column=1, padx=5)

        # Color pickers
        tk.Button(options_frame, text="QR Color", command=self.choose_fill_color, bg="#d9e7ff", font=("Segoe UI", 9)).grid(row=1, column=0, padx=10, pady=5)
        tk.Button(options_frame, text="BG Color", command=self.choose_bg_color, bg="#d9e7ff", font=("Segoe UI", 9)).grid(row=1, column=1, padx=5, pady=5)

        # Logo upload
        tk.Button(options_frame, text="Add Logo", command=self.choose_logo, bg="#c1ffd7", font=("Segoe UI", 9)).grid(row=2, column=0, padx=10, pady=5)
        tk.Button(options_frame, text="Remove Logo", command=self.remove_logo, bg="#ffd9d9", font=("Segoe UI", 9)).grid(row=2, column=1, padx=5, pady=5)

        # Buttons
        button_frame = tk.Frame(self.root, bg="#f3f6f9")
        button_frame.pack(pady=15)

        tk.Button(button_frame, text="Generate QR", command=self.generate_qr, bg="#2196f3", fg="white", font=("Segoe UI", 11, "bold"), width=15).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Save QR", command=self.save_qr, bg="#4caf50", fg="white", font=("Segoe UI", 11, "bold"), width=15).grid(row=0, column=1, padx=10)

        # QR Display
        self.preview_label = tk.Label(self.root, bg="#f3f6f9")
        self.preview_label.pack(pady=10)

        self.footer = tk.Label(self.root, text="Made with 💙 using Tkinter, qrcode & Pillow", bg="#f3f6f9", fg="#555", font=("Segoe UI", 9))
        self.footer.pack(side="bottom", pady=10)

    # ----------Functions ----------
    def choose_fill_color(self):
        color = colorchooser.askcolor(title="Choose QR Color")[1]
        if color:
            self.fill_color = color

    def choose_bg_color(self):
        color = colorchooser.askcolor(title="Choose Background Color")[1]
        if color:
            self.bg_color = color

    def choose_logo(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.ico")])
        if path:
            self.logo_path = path
            messagebox.showinfo("Logo Added", "Logo added successfully!")

    def remove_logo(self):
        self.logo_path = None
        messagebox.showinfo("Logo Removed", "Logo removed successfully!")

    def generate_qr(self):
        data = self.data_var.get().strip()
        if not data:
            messagebox.showerror("Error", "Please enter some data to generate QR Code.")
            return

        try:
            error_levels = {
                "L": qrcode.constants.ERROR_CORRECT_L,
                "M": qrcode.constants.ERROR_CORRECT_M,
                "Q": qrcode.constants.ERROR_CORRECT_Q,
                "H": qrcode.constants.ERROR_CORRECT_H,
            }

            qr = qrcode.QRCode(
                version=1,
                error_correction=error_levels[self.error_level.get()],
                box_size=10,
                border=4,
            )
            qr.add_data(data)
            qr.make(fit=True)

            qr_img = qr.make_image(fill_color=self.fill_color, back_color=self.bg_color).convert("RGB")

            # Add logo if available
            if self.logo_path:
                logo = Image.open(self.logo_path)
                qr_width, qr_height = qr_img.size
                logo_size = qr_width // 5
                logo = logo.resize((logo_size, logo_size))
                pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
                qr_img.paste(logo, pos)

            self.qr_image = qr_img
            self.display_qr(qr_img)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def display_qr(self, img):
        img_tk = ImageTk.PhotoImage(img.resize((250, 250)))
        self.preview_label.config(image=img_tk)
        self.preview_label.image = img_tk

    def save_qr(self):
        if not self.qr_image:
            messagebox.showerror("Error", "No QR code generated yet.")
            return

        path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
        if path:
            self.qr_image.save(path)
            messagebox.showinfo("Saved", f"QR Code saved successfully at:\n{os.path.abspath(path)}")


if __name__ == "__main__":
    root = tk.Tk()
    QRCodeApp(root)
    root.mainloop()
