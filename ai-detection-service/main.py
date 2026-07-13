import cv2
import numpy as np
import tensorflow as tf
from keras.models import load_model
from dotenv import load_dotenv

load_dotenv()



# Load YOLOv4 model
net = cv2.dnn.readNet("yolov4.weights", "yolov4.cfg")
classes = []
with open("coco.names", "r") as f:
    classes = [line.strip() for line in f.readlines()]
layer_names = net.getLayerNames()
#output_layers = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]
try:
    output_layers = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]
except Exception as e:
    print("Error occurred while constructing output layers:", e)
    output_layers = []  # or handle the error in an appropriate way

# Load CNN model for classification
classifier = load_model("dog_vs_cat_classifier.h5")

# Function to preprocess image for classification
def preprocess_image(img):
    img = cv2.resize(img, (150, 150))
    img = img / 255.0  # Normalize pixel values
    img = np.expand_dims(img, axis=0)  # Add batch dimension
    return img

# Function to classify detected animals as cat or dog
def classify_animal(image):
    img = preprocess_image(image)
    prediction = classifier.predict(img)
    #class_index = np.argmax(prediction)
    if prediction <= 0.5:
        return "cat"
    elif prediction > 0.5:
        return "dog"
    else:
        return "unknown"


import os
from inference_sdk import InferenceHTTPClient

CLIENT = InferenceHTTPClient(
    api_url="https://detect.roboflow.com",
    api_key=os.environ["ROBOFLOW_API_KEY"]
)
def detect_face_v3(image) :
    result = CLIENT.infer(image, model_id="dog-and-cat-face-detection/1")
    #print(result['predictions'])
    #print(result['predictions'][0].values())
    x = int(result['predictions'][0]['x'])
    y = int(result['predictions'][0]['y'])
    w = int(result['predictions'][0]['width'])
    h = int(result['predictions'][0]['height'])

    label = result['predictions'][0]['class']

    #cv2.rectangle(image, (int(x - w / 2), int(y - h / 2)), (int(x + w / 2), int(y + h / 2)), (0, 255, 0), 2)

    #cv2.putText(image, label, (x + w, y + h), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
    image_resized = cv2.resize(image, (800, 600))
    #cv2.imshow("Result", image_resized)
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()
    return image[int(y - h / 2) : int(y + h / 2), int(x - w / 2) : int(x + w / 2)]
def detect_animals_v2(image):
    blob = cv2.dnn.blobFromImage(image, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(output_layers)
    class_ids = []
    confidences = []
    boxes = []
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > 0.5:
                center_x = int(detection[0] * image.shape[1])
                center_y = int(detection[1] * image.shape[0])
                w = int(detection[2] * image.shape[1])
                h = int(detection[3] * image.shape[0])
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)
                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)
    indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
    for i in range(len(boxes)):
        if i in indexes:
            x, y, w, h = boxes[i]
            label = str(classes[class_ids[i]])
            #cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
            #cv2.putText(image, label, (x, y + 30), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
            object_image = image[y:y+h, x:x+w]
            #animal_type = classify_animal(image[y:y+h, x:x+w])
            #cv2.putText(image, animal_type, (x, y + 60), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
    image = cv2.resize(image, (800, 600))
    #cv2.imshow("Result", image)
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()
    return object_image



model_2 = load_model("lmks_1.h5")
import math
from PIL import Image


def euclidean_distance(a, b):
    x1 = a[0];
    y1 = a[1]
    x2 = b[0];
    y2 = b[1]

    return math.sqrt(((x2 - x1) * (x2 - x1)) + ((y2 - y1) * (y2 - y1)))

def align_face_with_eye_detector_v4(img):


    image = img / 225.0
    #image = img
    image = cv2.resize(image, (224, 224))
    img_raw = img.copy()
    image = np.expand_dims(image, axis=0)
    land_marks = model_2.predict(image)
    #print(land_marks[0])
    # left_eye_center = (int(np.round(land_marks[0][0] * scale_x)), int(np.round(land_marks[0][1] * scale_y)) )
    # right_eye_center = (int(np.round(land_marks[0][0] * scale_x)), int(np.round(land_marks[0][1] * scale_y)))
    left_eye_center = (int(land_marks[0][0]), int(land_marks[0][1]))
    # print(left_eye_center)
    # right_eye_center = (int(np.round(land_marks[0][2] * scale_x)), int(np.round(land_marks[0][3] * scale_y)) )
    # left_eye_center = (int(np.round(land_marks[0][2] * scale_x)), int(np.round(land_marks[0][3] * scale_y)))
    right_eye_center = (int(land_marks[0][2]), int(land_marks[0][3]))
    # print(right_eye_center)
    left_eye_x = left_eye_center[0]
    left_eye_y = left_eye_center[1]

    right_eye_x = right_eye_center[0]
    right_eye_y = right_eye_center[1]

    if left_eye_y > right_eye_y:
        point_3rd = (right_eye_x, left_eye_y)
        direction = -1  # rotate same direction to clock
        #print("rotate to clock direction")
    else:
        point_3rd = (left_eye_x, right_eye_y)
        direction = 1  # rotate inverse direction of clock
        #print("rotate to inverse clock direction")

    # ----------------------

    a = euclidean_distance(left_eye_center, point_3rd)
    b = euclidean_distance(right_eye_center, point_3rd)
    c = euclidean_distance(right_eye_center, left_eye_center)

    # print("left eye: ", left_eye_center)
    # print("right eye: ", right_eye_center)
    # print("additional point: ", point_3rd)
    # print("triangle lengths: ",a, b, c)
    try :
        cos_a = (b * b + c * c - a * a) / (2 * b * c)
    except ZeroDivisionError:
        # Handle the division by zero error here
        cos_a = 0  # or raise an exception, log an error, e
    # print("cos(a) = ", cos_a)
    angle = np.arccos(cos_a)
    # print("angle: ", angle," in radian")

    angle = (angle * 180) / math.pi
    #print("angle: ", angle, " in degree")

    if direction == -1:
        angle = 90 - angle

    #print("angle: ", angle, " in degree")

    # --------------------
    # rotate image




    new_img = Image.fromarray(img_raw)

    new_img = np.array(new_img.rotate(direction * angle))
    new_img = cv2.resize(new_img, (224, 224))
    # cv2.line(new_img, left_eye_center, right_eye_center, (255, 0, 0))

    return new_img


def extract_features_2(img ) :



    if img.shape[0] >= 500 :

        x = detect_animals_v2(img)
        #x = cv2.resize(x, (224, 224))
        #x = np.expand_dims(x, axis=0)
    else :
        x = img


    y = detect_face_v3(x)

    aligned_face = align_face_with_eye_detector_v4(y)

    return aligned_face


