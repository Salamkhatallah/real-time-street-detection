from ultralytics import YOLO
import cv2
import json
from datetime import datetime 

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

while True:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    print("\nChoose input type:")
    print("1. Image")
    print("2. Video")

    choice = input("Enter your choice (1 or 2): ")

    # IMAGE DETECTION
    if choice == "1":

        image_path = input("Enter image path: ")

        image = cv2.imread(image_path)

        results = model(image)

        annotated_image = results[0].plot()

        output_path = f"results/result_{timestamp}.jpg"


        cv2.imwrite(output_path, annotated_image)

        detected_objects = []

        for result in results:
            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = model.names[class_id]
                confidence = float(box.conf[0])

                detected_objects.append(class_name)

                print(f"{class_name} - {confidence:.2f}")

        cv2.imshow("Real-Time Street Detection", annotated_image)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        print("\nDetection completed successfully!")
        print(f"Result saved to: {output_path}")
        object_counts = {}

        for obj in detected_objects:

            if obj not in object_counts:
                object_counts[obj] = 0

            object_counts[obj] += 1

        with open(f"results/detection_logs_{timestamp}.json", "w") as file:
            json.dump(object_counts, file, indent=4)
                

    # VIDEO DETECTION
    elif choice == "2":

        video_path = input("Enter video path: ")

        cap = cv2.VideoCapture(video_path)

        frame_width = int(cap.get(3))
        frame_height = int(cap.get(4))
        fps = int(cap.get(cv2.CAP_PROP_FPS))

        output_path = f"results/output_video_{timestamp}.mp4"

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')

        out = cv2.VideoWriter(
            output_path,
            fourcc,
            fps,
            (frame_width, frame_height)
        )

        object_counts = {}

        while cap.isOpened():

            success, frame = cap.read()

            if not success:
                break

            results = model(frame)

            annotated_frame = results[0].plot()

            for result in results:
                for box in result.boxes:

                    class_id = int(box.cls[0])
                    class_name = model.names[class_id]
                    confidence = float(box.conf[0])

                    if class_name not in object_counts:
                        object_counts[class_name] = 0

                    object_counts[class_name] += 1

                    print(f"{class_name} - {confidence:.2f}")

            out.write(annotated_frame)

            cv2.imshow("Real-Time Street Detection", annotated_frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        out.release()
        cv2.destroyAllWindows()

        with open(f"results/detection_logs_{timestamp}.json", "w") as file:
            json.dump(object_counts, file, indent=4)

        print("\nDetection completed successfully!")
        print(f"Output video saved to: {output_path}")

        print("\nObject Counts:")

        for obj, count in object_counts.items():
            print(f"{obj}: {count}")

    else:
        print("Invalid choice!")

    # Ask user to continue
    again = input("\nDo you want to process another file? (y/n): ")

    if again.lower() != "y":
        print("\nExiting program...")
        break