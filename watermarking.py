import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageFont

class WatermarkApp:
    def __init__(self, root):
        """
        Initialise l'application de watermarking.

        :param root: Tk - La fenêtre principale de l'application.
        """
        self.root = root
        self.root.title("Application de Watermarking")
        
        self.label_image = tk.Label(root, text="Sélectionnez une image :")
        self.label_image.pack(pady=10)

        self.button_select = tk.Button(root, text="Choisir une image", command=self.select_image)
        self.button_select.pack(pady=5)

        self.label_watermark = tk.Label(root, text="Texte du watermark :")
        self.label_watermark.pack(pady=10)

        self.entry_watermark = tk.Entry(root)
        self.entry_watermark.pack(pady=5)

        self.button_add_watermark = tk.Button(root, text="Ajouter Watermark", command=self.add_watermark)
        self.button_add_watermark.pack(pady=20)

        self.image_path = None

    def select_image(self):
        """
        Ouvre un dialogue pour sélectionner une image.
        """
        self.image_path = filedialog.askopenfilename(title="Sélectionnez une image", 
                                                      filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
        if not self.image_path:
            messagebox.showwarning("Avertissement", "Aucune image sélectionnée.")

    def add_watermark(self):
        """
        Ajoute le texte en tant que watermark à l'image sélectionnée.
        """
        if not self.image_path:
            messagebox.showwarning("Avertissement", "Veuillez d'abord sélectionner une image.")
            return
        
        watermark_text = self.entry_watermark.get()
        if not watermark_text:
            messagebox.showwarning("Avertissement", "Veuillez entrer un texte pour le watermark.")
            return
        
        try:
            # Ouvre l'image
            original = Image.open(self.image_path).convert("RGBA")
            width, height = original.size

            # Crée une image pour le watermark
            watermark = Image.new("RGBA", original.size)
            draw = ImageDraw.Draw(watermark)

            # Choisit une police et une taille (vous pouvez changer la police si nécessaire)
            font = ImageFont.load_default()
            
            # Positionne le texte au centre
            text_width, text_height = draw.textsize(watermark_text, font)
            position = (width // 2 - text_width // 2, height // 2 - text_height // 2)

            # Dessine le texte sur l'image du watermark
            draw.text(position, watermark_text, fill=(255, 255, 255, 128), font=font)  # Texte blanc avec transparence

            # Combine l'image originale avec le watermark
            watermarked_image = Image.alpha_composite(original, watermark)

            # Sauvegarde l'image avec le watermark
            watermarked_image.show()  # Affiche l'image avec le watermark
            watermarked_image.save("watermarked_image.png")
            messagebox.showinfo("Succès", "Le watermark a été ajouté et l'image a été sauvegardée sous 'watermarked_image.png'.")
        
        except Exception as e:
            messagebox.showerror("Erreur", f"Une erreur s'est produite : {e}")

# Création de la fenêtre principale
if __name__ == "__main__":
    root = tk.Tk()
    app = WatermarkApp(root)
    root.mainloop()
