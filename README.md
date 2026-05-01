# Real-Time Street Detection 🚦

AI-powered street object detection system using YOLOv8 and OpenCV with support for both image and video analysis.

## Features
- Image object detection
- Real-time video detection
- Confidence score reporting
- Object counting
- Detection log generation (JSON)
- Interactive command-line interface
- Automatic timestamped result saving

## Technologies Used
- Python
- YOLOv8
- OpenCV
- Ultralytics

## Project Structure
real-time-street-detection/
│
├── images/
├── videos/
├── results/
├── main.py
├── requirements.txt
└── README.md

## How to Run

### Install dependencies
pip install -r requirements.txt

### Run the project
python main.py

## Example Workflow

1. Choose input type:
   - Image
   - Video

2. Enter file path

3. Detection results are:
   - displayed in real-time
   - saved automatically in the results/ folder

## Output Examples

- Detection images
- Processed videos
- JSON detection logs

## Future Improvements
- Real-time webcam detection
- Object tracking
- Traffic density analysis
- Streamlit web interface
- Deployment support

## Sample Detection

![Detection Result](results/result_20260501_110716.jpg)

## Video Detection Sample

![Video Detection](results/video_detection_sample1.jpg)
![Video Detection](results/video_detection_sample2.jpg)

## Live Detection Preview

![Street Detection](results/Demo.gif)

## Author
Salam Atallah