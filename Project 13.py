import os
import cv2
import matplotlib.pyplot as plt
import numpy as np
import tkinter as tk
from tkinter import filedialog

source_folder = "Images"
os.makedirs(source_folder, exist_ok=True)

print("=========================================")
print("Welcome to the Image Editor!")
print("=========================================")
print("1: Use the 'spongebob.jpg' trial image")
print("2: Choose a custom image from your computer")
mode_choice = input("Select an option (1 or 2): ").strip()

if mode_choice == "2":
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    
    print("\nSelect an image file from the window popup...")
    user_input = filedialog.askopenfilename(
        title="Select an Image to Edit",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png"), ("All Files", "*.*")]
    )
    root.destroy()
    
    if user_input == "":
        print("No file selected. Defaulting to Spongebob trial image.")
        image_path = os.path.join(source_folder, "spongebob.jpg")
        image_filename = "spongebob.jpg"
    else:
        image_path = user_input
        image_filename = os.path.basename(user_input)
else:
    image_path = os.path.join(source_folder, "spongebob.jpg")
    image_filename = "spongebob.jpg"

original_img = cv2.imread(image_path)

if original_img is None:
    print(f"\nError: Could not find or load the image at '{image_path}'.")
    print("Please check the path/file and try again!")
else:
    subject_name = os.path.splitext(image_filename)[0].capitalize()
    current_working_img = original_img.copy()
    
    def show_short_menu():
        print("\n--- IMAGE EDITOR OPTIONS ---")
        print("a: Show Original Image")
        print("b: Convert to Grayscale")
        print("c: Crop Image")
        print("d: Rotate Image")
        print("e: Increase Brightness")
        print("s: Save")
        print("x: Exit")
        print("-------------------------------")

    print("=========================================")
    print(f"Loaded: {image_filename} successfully!")
    print("=========================================")
    print("Feel free to apply different edits and save your masterpiece!")
    print("=========================================")
    show_short_menu()

    while True:
        choice = input("\nWhat would you like to do next? Choice (a, b, c, d, e, s, x): ").strip().lower()

        if choice == 'a':
            print("\nRunning: Show Original Image...")
            current_working_img = original_img.copy()
            
            plt.imshow(cv2.cvtColor(current_working_img, cv2.COLOR_BGR2RGB))
            plt.title(f"Original {subject_name}! (Close this window to continue)")
            plt.axis("off")
            plt.show()
            
            show_short_menu()

        elif choice == 'b':
            print("\nRunning: Convert to Grayscale...")
            gray = cv2.cvtColor(current_working_img, cv2.COLOR_BGR2GRAY)
            current_working_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            
            plt.imshow(cv2.cvtColor(current_working_img, cv2.COLOR_BGR2RGB))
            plt.title(f"{subject_name} turned gray! (Close this window to continue)")
            plt.axis("off")
            plt.show()
            
            show_short_menu()

        elif choice == 'c':
            print("\nRunning: Crop Image...")
            h, w = current_working_img.shape[:2]
            current_working_img = current_working_img[int(h*0.2):int(h*0.8), int(w*0.2):int(w*0.8)]
            
            plt.imshow(cv2.cvtColor(current_working_img, cv2.COLOR_BGR2RGB))
            plt.title(f"{subject_name} got cropped! (Close this window to continue)")
            plt.axis("off")
            plt.show()
            
            show_short_menu()

        elif choice == 'd':
            print("\nRunning: Rotate Image...")
            h, w = current_working_img.shape[:2]
            matrix = cv2.getRotationMatrix2D((w // 2, h // 2), 45, 1.0)
            current_working_img = cv2.warpAffine(current_working_img, matrix, (w, h))
            
            plt.imshow(cv2.cvtColor(current_working_img, cv2.COLOR_BGR2RGB))
            plt.title(f"{subject_name} got spun around! (Close this window to continue)")
            plt.axis("off")
            plt.show()
            
            show_short_menu()

        elif choice == 'e':
            print("\nRunning: Increase Brightness...")
            current_working_img = cv2.add(current_working_img, np.array([50.0, 50.0, 50.0, 0.0]))
            
            plt.imshow(cv2.cvtColor(current_working_img, cv2.COLOR_BGR2RGB))
            plt.title(f"{subject_name} is shining bright! (Close this window to continue)")
            plt.axis("off")
            plt.show()
            
            show_short_menu()

        elif choice == 's':
            print("\nRunning: Save Image...")
            
            root = tk.Tk()
            root.withdraw()
            root.attributes("-topmost", True)
            
            initial_name = f"edited_{image_filename}"
            save_path = filedialog.asksaveasfilename(
                initialdir=os.path.abspath(source_folder),
                initialfile=initial_name,
                title="Save your masterpiece",
                filetypes=[("JPEG Image", "*.jpg"), ("PNG Image", "*.png"), ("All Files", "*.*")]
            )
            root.destroy()
            
            if save_path:
                if not save_path.endswith(('.jpg', '.jpeg', '.png')):
                    save_path += '.jpg'
                cv2.imwrite(save_path, current_working_img)
                print(f"Success! Saved directly to: {save_path}")
            else:
                print("Save canceled.")
                
            show_short_menu()

        elif choice == 'x':
            print("\nExiting...")
            break
            
        else:
            print("\nInvalid choice. Look at the options below and try again!")
            show_short_menu()