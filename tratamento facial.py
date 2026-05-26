import cv2
from deepface import DeepFace

#imsg1_path = 



models = [
    "VGG-Face", "Facenet", "Facenet512", "OpenFace", "DeepFace",
    "DeepID", "ArcFace", "Dlib", "SFace", "GhostFaceNet",
    "Buffalo_L",
]


result= DeepFace.verify(
    img1_path = "img1.jpg",
    img2_path = "img2.jpg",
    model_name = models[2], #aqui é problema, creio que o orimeiro seja o melhor
    enforce_detection=False
)

print(result) #: dict 