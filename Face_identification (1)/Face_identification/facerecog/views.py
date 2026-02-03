from django.shortcuts import render
# from review.models import Review
# Create your views here.

def homebase(request):
    return render(request,'temp/homebase.html')
def readmore(request):
    return render(request,'temp/readmore.html')
def adminread(request):
    return render(request,'temp/adminread.html')
def hodread(request):
    return render(request,'temp/hodread.html')
def studentread(request):
    return render(request,'temp/studentread.html')

from django.http import HttpResponse
import subprocess


# 2222222222222222222222222222222222222222222222222222222222222222222

import dlib
import cv2
import numpy as np
import os
from datetime import datetime
import pymysql

import threading

# Initialize dlib models
detector = dlib.get_frontal_face_detector()
shape_predictor = dlib.shape_predictor("D:\\Games\\shape_predictor_68_face_landmarks.dat")
face_rec_model = dlib.face_recognition_model_v1("D:\\Games\\dlib_face_recognition_resnet_model_v1.dat")


# def savedata(sql):
#     db = pymysql.connect(host="localhost",port=3309, user="root", password="", database="stuspot")
#     c = db.cursor()
#     c.execute(sql)
#     db.commit()
#     c.close()
#     db.close()


def getdata(sql):
    db = pymysql.connect(host="localhost",port=3306, user="root", password="root", database="face_identification")
    c = db.cursor()
    c.execute(sql)
    rec = c.fetchall()
    db.commit()
    c.close()
    db.close()
    return rec


# Function to encode a face image
def get_face_descriptor(image_path):
    image = cv2.imread(image_path)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    faces = detector(rgb_image)
    if len(faces) == 0:
        return None

    shape = shape_predictor(rgb_image, faces[0])
    descriptor = face_rec_model.compute_face_descriptor(rgb_image, shape)
    return np.array(descriptor)


# Load all known face encodings

# import os
#
# directory = "D:\\Algorithms\\leaf\\static\\face"
#
# files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
# print(files)

def load_known_faces():
    known_faces = []
    folder_path = "C:\\Users\\SANJAY\Downloads\\Face_identification (1)\Face_identification\\static"
    rec = getdata("select * from user")
    for r in rec:
        print(r[1])
        # path = os.path.join(folder_path, "ash.jpg")
        path = os.path.join(folder_path, r[6])
        name = str(r[0]) + "-" + r[1]
        descriptor = get_face_descriptor(path)
        if descriptor is not None:
            known_faces.append((name, descriptor))
            print(f"[+] Loaded encoding for {name}")
        else:
            print(f"[!] No face found in {filename}")


    return known_faces


# Compare function

def compare_faces(known_faces, face_descriptor, threshold=0.98):
    best_match = ("Unknown", 0.0)  # name, similarity%

    for name, known_descriptor in known_faces:
        dist = np.linalg.norm(known_descriptor - face_descriptor)
        similarity = 1 - (dist / threshold)  # normalized similarity (0 to 1)
        similarity_percentage = similarity * 100
        print(similarity_percentage )

        if similarity_percentage >= 50 and similarity_percentage > best_match[1]:
            best_match = (name, similarity_percentage)

    return best_match




# Load known faces
known_faces = load_known_faces()

# Open webcam
cap = cv2.VideoCapture(0)
print("Press 'q' to quit.")
def process_fac():
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        faces = detector(rgb_frame)

        for face in faces:
            shape = shape_predictor(rgb_frame, face)
            descriptor = face_rec_model.compute_face_descriptor(rgb_frame, shape)
            descriptor = np.array(descriptor)

            name, distance = compare_faces(known_faces, descriptor)

            if 'Unknown' in name:
                pass
            else:
                dt = datetime.now()
                dt1 = dt.strftime("%Y-%m-%d")
                tm = dt.strftime("%H:%M") + ":00"

                recc = name.split('-')
                # print(recc)
                id = recc[0]

                # to save data
                # sql = "select * from attendence where student_id='" + id + "' and date='" + dt1 + "' and time='" + tm + "'"
                # records = getdata(sql)
                # # print(records)
                # if len(records) <= 0:
                #     sql = "INSERT INTO `attendence` (`student_id`, `room`, `date`, `time`) VALUES ('" + id + "', '2', '" + dt1 + "', '" + tm + "')"
                #     savedata(sql)

            left, top, right, bottom = face.left(), face.top(), face.right(), face.bottom()
            label = f"{name} ({distance:.2f})" if distance else name
            # label = f"{name}" if distance else name
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, label, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

        cv2.imshow("Face Recognition - Dlib", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


# 2222222222222222222222222222222222222222222222222222222222222222222
from django.http import HttpResponseRedirect
def callbat(request):
    thread = threading.Thread(target=process_fac)
    thread.start()
    return HttpResponseRedirect("/temp/home/")