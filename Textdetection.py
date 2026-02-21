import cv2
import pytesseract
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# 🔴 Make sure this path matches your installation
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class TextDetectionApp:
    def __init__(self, root):   # ✅ fixed __init__
        self.root = root
        self.root.title("Text Detection App")
        self.root.configure(bg="light green")

        # Canvas to show image/video
        self.canvas = tk.Canvas(root, width=800, height=500, bg="white")
        self.canvas.pack(pady=10)

        # Text box to display detected text
        self.detected_text_widget = tk.Text(root, height=12, width=60)
        self.detected_text_widget.pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(root, bg="green")
        btn_frame.pack()

        tk.Button(btn_frame, text="Use Camera", command=self.start_camera, width=15).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Open Image", command=self.open_image, width=15).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Copy Text", command=self.copy_text, width=15).grid(row=0, column=2, padx=5)

        # Language selection
        self.language_var = tk.StringVar(value="eng")
        tk.Label(root, text="Select Language:", bg="light green").pack()
        tk.OptionMenu(root, self.language_var, "eng", "hin", "tel", "tam", "rus").pack()

        self.cap = None
        self.image_path = None

    # -------------------------------
    # Camera Mode
    # -------------------------------
    def start_camera(self):
        self.image_path = None
        self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Windows fix
        self.video_loop()

    def video_loop(self):
        if self.cap is not None:
            ret, frame = self.cap.read()
            if ret:
                self.process_frame(frame)
                self.root.after(10, self.video_loop)

    # -------------------------------
    # Image Mode
    # -------------------------------
    def open_image(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None

        self.image_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")]
        )

        if self.image_path:
            frame = cv2.imread(self.image_path)
            self.process_frame(frame)

    # -------------------------------
    # OCR Processing
    # -------------------------------
    def process_frame(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # OCR detection
        text = pytesseract.image_to_string(gray, lang=self.language_var.get())

        # Show image
        frame = cv2.resize(frame, (800, 500))
        img = ImageTk.PhotoImage(Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)))
        self.canvas.create_image(0, 0, anchor=tk.NW, image=img)
        self.canvas.image = img

        # Show detected text
        self.detected_text_widget.delete(1.0, tk.END)
        self.detected_text_widget.insert(tk.END, text)

    # -------------------------------
    # Copy Text
    # -------------------------------
    def copy_text(self):
        text = self.detected_text_widget.get(1.0, tk.END)
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("Copied", "Detected text copied!")

# -------------------------------
# Run Application
# -------------------------------
if __name__ == "__main__":   # ✅ fixed main block
    root = tk.Tk()
    app = TextDetectionApp(root)
    root.mainloop()

    if app.cap is not None:
        app.cap.release()
    cv2.destroyAllWindows()