import tkinter as tk
import time
from PIL import Image, ImageTk

# Main window code
root = tk.Tk()
root.title("Photo Slideshow")
root.geometry("900x900")

# List of image paths
image_paths =  [
               r"C:\Users\HP\OneDrive\Desktop\Album\Sung Jin Woo.jpg",
               r"C:\Users\HP\OneDrive\Desktop\Album\Sukuna.png",
               r"C:\Users\HP\OneDrive\Desktop\Album\Itachi.jpg",
               r"C:\Users\HP\OneDrive\Desktop\Album\Gojo.jpg",
               r"C:\Users\HP\OneDrive\Desktop\Album\Genryusai Yamamoto.jpg"
]

image_size = (700, 700)
images =[]
for path in image_paths:
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img) # Adding each image in the list

# Convert PIL images into Tkinter Compatible Image
final_images = []
for img in images:
    photo = ImageTk.PhotoImage(img)
    final_images.append(photo) # Adding each image in the list

# Label widget to display the images

image_label = tk.Label(root)
image_label.pack(pady=30)

#Slideshow function

def slideShow():
    for photo in final_images:
        image_label.config(image = photo)
        image_label.image = photo
        root.update()
        time.sleep(2)

#Button
play_button = tk.Button(
    root,
    text="Play the Slideshow",
    font = ("Arial",17),
    command = slideShow
)

play_button.pack(pady = 40)

root.mainloop()