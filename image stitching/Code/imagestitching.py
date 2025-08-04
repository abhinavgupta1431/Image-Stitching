import cv2
import os

def capture_multiple_images():
    cap = cv2.VideoCapture(0)
    images = []

    if not os.path.exists("Images"):
        os.makedirs("Images")

    print("Press 'c' to capture an image. Press ESC to finish capturing.")
    img_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Webcam", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('c'):
            img_count += 1
            images.append(frame.copy())
            filename = os.path.join("Images", f"img{img_count}.jpg")
            cv2.imwrite(filename, frame)
            print(f"Captured image {img_count} and saved as {filename}")
        elif key == 27:
            print("Finished capturing.")
            break

    cap.release()
    cv2.destroyAllWindows()
    return images

def stitch_images(images):
    stitcher = cv2.Stitcher_create()
    status, panorama = stitcher.stitch(images)

    if status == cv2.Stitcher_OK:
        print("Stitching successful!")
        return panorama
    else:
        print(f"Stitching failed with error code {status}")
        return None

def main():
    images = capture_multiple_images()
    if len(images) < 2:
        print("Need at least two images to stitch.")
        return

    panorama = stitch_images(images)
    if panorama is not None:
        cv2.imshow("Panorama", panorama)
        cv2.imwrite("panorama.jpg", panorama)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        print("Panaroma saved as 'panorama.jpg'.")
    else:
        print("Could not create panaroma.")

if __name__ == "__main__":
    main() 
