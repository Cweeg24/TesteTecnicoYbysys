'''
Teste Técnico Ybysys
Segmentação por HSV e K-Means
Por: Caio Weege Moreira

 Exemples of cli
 python segment.py --input samples/img5.jpg --method hsv --target blue --show
 python segment.py --input samples/img5.jpg --method kmeans --target green --k 3 --color-space hsv --show
 python segment.py --webcam --method hsv --target green --show
 # Webcam exemple (HSV ONLY)
'''

#Libraries
import cv2 as cv
import numpy as np
import argparse
import os
import time

#Function to segment using HSV
def segment_by_hsv(image, target, hmin, hmax, smin, smax, vmin, vmax):

    #Converting img to HSV
    hsvimage = cv.cvtColor(image, cv.COLOR_BGR2HSV)

    #Dening default limit values in hsv space
    if target == "green":
        default_lower = np.array([35, 50, 50])  # [h,s,v]
        default_upper = np.array([85, 255, 255])
        overlay_color = (0, 255, 0)
    elif target == "blue":
        default_lower = np.array([90, 50, 50])
        default_upper = np.array([130, 255, 255])
        overlay_color = (255, 0, 0)
    else:
        raise ValueError("Target inválido. Use 'green' ou 'blue'.")

    #Defining limit values by terminal
    if hmin is not None:
        h_val = hmin
    else:
        h_val = default_lower[0]
    if smin is not None:
        s_val = smin
    else:
        s_val = default_lower[1]
    if vmin is not None:
        v_val = vmin
    else:
        v_val = default_lower[2]

    lower = np.array([h_val, s_val, v_val])

    if hmax is not None:
        h_val = hmax
    else:
        h_val = default_upper[0]
    if smax is not None:
        s_val = smax
    else:
        s_val = default_upper[1]
    if vmax is not None:
        v_val = vmax
    else:
        v_val = default_upper[2]

    upper = np.array([h_val, s_val, v_val])

    #Creating mask
    mask = cv.inRange(hsvimage, lower, upper)

    #Creating Overlay
    overlay = image.copy()
    overlay[mask > 0] = (   #Mixing 50% Original color 50% pure color
            0.5 * overlay[mask > 0] + 0.5 * np.array(overlay_color)
    ).astype(np.uint8) #Converting result to default data cv2

    return mask,overlay

#Function to segment using HSV
def segment_by_kmeans(image, target, k=2, color_space="hsv"):

    #Conveting img to space of color chosen
    if color_space == "hsv":
        img_processed = cv.cvtColor(image, cv.COLOR_BGR2HSV)
    elif color_space == "rgb":
        img_processed = cv.cvtColor(image, cv.COLOR_BGR2RGB)
    else:
        img_processed = image.copy()

    #Transforming img in a list of pixels
    pixels = img_processed.reshape((-1, 3))
    pixels = np.float32(pixels) #Need to be float

    #Stopping and execution criteria
    criteria = (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 100, 1.0)
    _, labels, centers = cv.kmeans(pixels, k, None, criteria, 10, cv.KMEANS_RANDOM_CENTERS)

    #For distance calculation
    centers = centers.astype(np.float32)

    #Choose next cluster
    if target == "green":
        if color_space == "hsv":
            color_target = np.array([60.0, 150.0, 150.0], dtype=np.float32)
        else:
            color_target = np.array([50.0, 200.0, 50.0], dtype=np.float32)
        overlay_color = (0, 255, 0)

    elif target == "blue":
        if color_space == "hsv":
            color_target = np.array([120.0, 150.0, 150.0], dtype=np.float32)
        else:
            color_target = np.array([50.0, 50.0, 200.0], dtype=np.float32)
        overlay_color = (255, 0, 0)
    else:
        raise ValueError("Target inválido. Use 'green' ou 'blue'.")

    #Calculating closest centroid
    distances = np.linalg.norm(centers - color_target, axis=1)
    chosen_cluster = np.argmin(distances)

    #Creating mask
    mask = (labels.flatten() == chosen_cluster).astype(np.uint8) * 255
    mask = mask.reshape(image.shape[:2])

    #Creating overlay
    overlay = image.copy()
    overlay[mask > 0] = (  # Mixing 50% Original color 50% pure color
            0.5 * overlay[mask > 0] + 0.5 * np.array(overlay_color)
    ).astype(np.uint8)  # Converting result to default data cv2

    return mask,overlay

#Function to reshape windows
def show_img(mask, overlay):

    imag_shape = overlay.shape

    if imag_shape[1] > 640 or imag_shape[0] > 480:
        resized_overlay = cv.resize(overlay, (640, 480), interpolation=cv.INTER_AREA)
        resized_mask = cv.resize(mask, (640, 480), interpolation=cv.INTER_AREA)
    else:
        resized_overlay = overlay
        resized_mask = mask

    cv.imshow("Mask", resized_mask)
    cv.imshow("Overlay", resized_overlay)

#Main
# MAIN
if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Image segmentation of images or webcam by HSV or K-Means"
    )

    # Arguments
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--input", help="Input image path.")
    input_group.add_argument(
        "--webcam", action="store_true",
        help="Webcam capture (Just in --method hsv)."
    )

    parser.add_argument(
        "--method", required=True, choices=["hsv", "kmeans"],
        help="Method of segmentation: 'hsv' or 'kmeans'."
    )
    parser.add_argument(
        "--target", required=True, choices=["green", "blue"],
        help="Target color: 'green' ou 'blue'."
    )

    #HSV limit flags
    parser.add_argument("--hmin", type=int, help="H-min for HSV.")
    parser.add_argument("--hmax", type=int, help="H-max for HSV.")
    parser.add_argument("--smin", type=int, help="S-min for HSV.")
    parser.add_argument("--smax", type=int, help="S-max for HSV.")
    parser.add_argument("--vmin", type=int, help="V-min for HSV.")
    parser.add_argument("--vmax", type=int, help="V-max for HSV.")

    #K-Means flags
    parser.add_argument("--k", type=int, default=2, help="Number of clusters for K-Means (default: 2).")
    parser.add_argument(
        "--color-space", default="hsv", choices=["bgr", "rgb", "hsv"],
        help="Color space for K-Means (default: hsv)."
    )

    #Exibition flag
    parser.add_argument("--show", action="store_true", help="Show images.")

    args = parser.parse_args()


    #Execution: Webcam X Image
    if args.webcam:
        # K-means was not applied for Webcam
        if args.method == "kmeans":
            parser.error("--webcam mode is only supported with --method hsv due to real-time performance.")

        print("\n" + "=" * 50)
        print("Starting webcam capture (HSV). Press 'q' to exit.")
        print("-" * 50 + "\n")

        cap = cv.VideoCapture(0)
        if not cap.isOpened():
            print("Error opening webcam.")
        else:
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret: break

                #Applies HSV segmentation
                mask, overlay = segment_by_hsv(frame, args.target, args.hmin, args.hmax, args.smin, args.smax,
                                               args.vmin, args.vmax)

                if args.show:
                    show_img(mask, overlay)

                if cv.waitKey(1) & 0xFF == ord('q'): break

            cap.release()
            cv.destroyAllWindows()
            print("Capture closed")

    else:  #Image mode
        start = time.time()

        image = cv.imread(args.input)
        if image is None:
            raise FileNotFoundError(f"Error: Image not found in '{args.input}'")

        #Choose method
        if args.method == "hsv":
            mask, overlay = segment_by_hsv(image, args.target, args.hmin, args.hmax, args.smin, args.smax, args.vmin,
                                           args.vmax)

            hmin_val = args.hmin if args.hmin is not None else 'default'
            hmax_val = args.hmax if args.hmax is not None else 'default'
            method_info = f"HSV (H: {hmin_val}-{hmax_val})"

        elif args.method == "kmeans":
            mask, overlay = segment_by_kmeans(image, args.target, k=args.k, color_space=args.color_space)
            method_info = f"K-Means (k={args.k}) - Color space: {args.color_space.upper()}"

        #Saving results
        os.makedirs("outputs", exist_ok=True)
        base = os.path.splitext(os.path.basename(args.input))[0]
        mask_path = os.path.join("outputs", f"{base}_mask.png")
        overlay_path = os.path.join("outputs", f"{base}_overlay.png")
        cv.imwrite(mask_path, mask)
        cv.imwrite(overlay_path, overlay)

        elapsed = time.time() - start
        segmented_percent = np.count_nonzero(mask) / mask.size * 100

        #Log
        print("\n" + "=" * 50)
        print(f"[INFO] Still Image Processing")
        print(f"[INFO] Method: {method_info} | Target: {args.target.upper()}")
        print("-" * 50)
        print(f"Execution time: {elapsed:.2f}s")
        print(f"Segmented pixels: {segmented_percent:.2f}%")
        print(f"Results saved in: {mask_path} e {overlay_path}")
        print("=" * 50 + "\n")

        if args.show:
            show_img(mask, overlay)
            cv.waitKey(0)
            cv.destroyAllWindows()







