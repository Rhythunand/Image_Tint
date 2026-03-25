import cv2
import numpy as np

def apply_color_filter(image, filter_type):
    filtered_image = image.copy()
    if filter_type == 'red_tint':
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 0] = 0
    
    elif filter_type == 'green_tint':
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0
    
    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0
    
    elif filter_type == 'increase_red':
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)
    
    elif filter_type == 'decrease_blue':
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)
    
    elif filter_type == 'decrease_red':
        filtered_image[:, :, 2] = cv2.subtract(filtered_image[:, :, 2], 50)

    elif filter_type == 'increase_green':
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], 50)
    
    return filtered_image

def save_image(image, filter_type):
    filename = input("Enter filename to save the image (without extension): ")
    cv2.imwrite(f"{filename} {filter_type}.jpg", image)

image_path = 'example.jpg'
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found")

else:
    filter_type = 'original'
    print("Press the following keys to apply filters: ")
    print("r - Red Tint")
    print("b - Blue Tint")
    print("g - Green Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("w - Decrease Red Intensity")
    print("s - Increase Green Intensity")
    print("q - Quit")

    while True:
        filtered_image = apply_color_filter(image, filter_type)
        cv2.imshow("Filtered Image", filtered_image)
        key = cv2.waitKey(0) & 0xFF

        if key == ord('q'):
            print("Exiting...")
            break 
    
        elif key == ord('r'):
            filter_type = 'red_tint'

        elif key == ord('b'):
            filter_type = 'blue_tint'
        
        elif key == ord('g'):
            filter_type = 'green_tint'
        
        elif key == ord('i'):
            filter_type = 'increase_red'
        
        elif key == ord('d'):
            filter_type = 'decrease_blue'
        
        elif key == ord('w'):
            filter_type = 'decrease_red'

        elif key == ord('s'): 
            filter_type = 'increase_green'
        
        else:
            print("Invalid Key! Please use 'r', 'b', 'g', 'i', 'd', 'w', 's' or 'q'")

        save_choice = input("Do you want to save the filtered image? (y/n): ")
        if save_choice.lower() == 'y':
            save_image(filtered_image, filter_type)
        else:
            print("Enter a valid choice (y/n)")
cv2.destroyAllWindows()