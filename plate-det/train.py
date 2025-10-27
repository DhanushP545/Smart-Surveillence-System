from ultralytics import YOLO

def main():
    # 'n' is the smallest, 's' is a good balance of speed and accuracy
    model = YOLO('yolov8s.pt')

    # Train the model
    # The 'data' argument points to your dataset's configuration file
    # The other arguments control the training process
    results = model.train(
        data='data/data.yaml',
        epochs=200,
        imgsz=640,
        batch=16,
        name='yolov8s_plate_detection' # Name for the output folder in 'runs/'
    )

if __name__ == '__main__':
    main()