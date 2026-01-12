Project Overview
This project implements  object detection pipeline to check whether a hand is wearing glove or not. The goal is to simulate to safety compliance system that can work on images captured from factory cameras. The system takes images as input, detects hands draws bounding boxes, and logs detection results in JSON format.

Dataset Used 
Dataset Type : Custom dataset
Source: Google Images(manually Collected)                        
I created my own dataset by manually collecting images from google images.                   
 The dataset contains:             
 The images of hands wearing gloves. Images of bare hands. Some images with mutiple people and mutiple and mutiple hands. This images were choose to reflect real-world scenarios such as different lighting coditions, backgrounds, and hand positions.

Model Used 
Model: YOLOv8 Nano(yolov8n.pt)    
Framework: Ultralytics YOLO (PyTorch-base)                   
 Why I selected YOLOv8 because:    
 It is fast and lightweight. Easy to use for beginners. Works well for real-time object detection. Requires minimul setup           A pre-trained YOLOv8 model was used for interface. This model was not fully trained on custom glove dataset due to time constraints.

Preprocessing or Training Done :
There is no custom training was performed. A pre-trained YOLOv8 Model was used only for interface. Images were processed directly without manual resizing or normalization. The focus wason buiding a complete detection and logging pipeline.

What Worked and What didn't :
What excautly Worked : The deteciton pipline runs end-to-end successfully. Annotated images are generated correctly. JSON logs are created for each input image. The script handles multiple images automatically.
What didn't Worked: Accuracy is limited because the model was not trained on glove-specfic data. 

How to Run the Script: 
Step 1: Install Independencies 
pip install ultralytics opencv-python                    
Step 2: Add Input Images 
Placing all .jpg images inside hte inpu_images/ folder.
Step 3: Run Detection 
python detection_script.py
Step 4 : Checking output 
>Annotated images are saved in the output/folder.
>JSON detection logs are saved in the logs/folder.

Final Conclusion : 
This project demostrated a practical computer vision pipeline with object detection, image annotation, and structured json logging. The system can be extended in the furture by training the model on glove-specific dataset to improve accuracy.