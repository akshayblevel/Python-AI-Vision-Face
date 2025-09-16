# pip install azure-cognitiveservices-vision-face
from azure.cognitiveservices.vision.face import FaceClient
from azure.cognitiveservices.vision.face.models import FaceAttributeType
from msrest.authentication import CognitiveServicesCredentials
import json

ENDPOINT = "https://akkifaceservice.cognitiveservices.azure.com/"
KEY = ""
IMAGE_URL = "https://github.com/user-attachments/assets/68628fa0-b5d0-4b20-9869-a0de9c6c3175"

face_client = FaceClient(ENDPOINT, CognitiveServicesCredentials(KEY))

face_attributes = [FaceAttributeType.head_pose]

detected_faces = face_client.face.detect_with_url(
        url=IMAGE_URL,
        return_face_id=False,
        return_face_landmarks=True,
        return_face_attributes=face_attributes
)

face_count = len(detected_faces)
print(f"Detected {face_count} face(s) in the image.\n")

if face_count == 0:
    print("No face detected.")
else:
    for i, face in enumerate(detected_faces, start=1):
        fa, fl = face.face_attributes, face.face_landmarks

        print(f"\nFace #{i}")
        print(f"  Glasses: {fa.glasses}")
        print("  Landmarks:")

        for name, point in fl.__dict__.items():
            if point:  
                print(f"    - {name.replace('_', ' ').title():<12}: {point.x}, {point.y}")

    print("\nFull JSON response for all faces:\n")
    print(json.dumps([face.serialize() for face in detected_faces], indent=2))

'''
OUTPUT:
    Face #1
  Glasses: None
  Landmarks:
    - Pupil Left  : 1193.5, 823.7
    - Pupil Right : 1317.3, 818.1
    - Nose Tip    : 1305.1, 867.1
    - Mouth Left  : 1247.9, 952.2
    - Mouth Right : 1340.3, 947.7
    - Eyebrow Left Outer: 1130.4, 805.5
    - Eyebrow Left Inner: 1233.3, 778.8
    - Eye Left Outer: 1175.3, 827.5
    - Eye Left Top: 1200.0, 814.9
    - Eye Left Bottom: 1199.7, 832.0
    - Eye Left Inner: 1224.1, 824.0
    - Eyebrow Right Inner: 1298.4, 779.7
    - Eyebrow Right Outer: 1365.6, 777.8
    - Eye Right Inner: 1304.7, 821.6
    - Eye Right Top: 1324.3, 810.4
    - Eye Right Bottom: 1324.6, 827.2
    - Eye Right Outer: 1344.3, 820.4
    - Nose Root Left: 1258.6, 824.2
    - Nose Root Right: 1290.6, 821.0
    - Nose Left Alar Top: 1267.1, 864.6
    - Nose Right Alar Top: 1317.8, 853.8
    - Nose Left Alar Out Tip: 1257.5, 889.7
    - Nose Right Alar Out Tip: 1335.1, 875.0
    - Upper Lip Top: 1305.5, 915.8
    - Upper Lip Bottom: 1306.2, 929.0
    - Under Lip Top: 1306.6, 940.8
    - Under Lip Bottom: 1308.7, 958.2

Face #2
  Glasses: None
  Landmarks:
    - Pupil Left  : 446.9, 535.6
    - Pupil Right : 485.6, 530.6
    - Nose Tip    : 476.9, 560.6
    - Mouth Left  : 457.0, 584.9
    - Mouth Right : 491.8, 578.9
    - Eyebrow Left Outer: 424.9, 529.3
    - Eyebrow Left Inner: 457.2, 521.6
    - Eye Left Outer: 440.3, 537.7
    - Eye Left Top: 446.6, 533.3
    - Eye Left Bottom: 447.3, 539.1
    - Eye Left Inner: 453.9, 535.7
    - Eyebrow Right Inner: 476.5, 519.5
    - Eyebrow Right Outer: 501.2, 514.8
    - Eye Right Inner: 479.5, 532.9
    - Eye Right Top: 484.8, 528.8
    - Eye Right Bottom: 485.9, 533.6
    - Eye Right Outer: 491.1, 530.1
    - Nose Root Left: 462.3, 535.8
    - Nose Root Right: 474.3, 534.0
    - Nose Left Alar Top: 463.4, 555.4
    - Nose Right Alar Top: 481.7, 552.5
    - Nose Left Alar Out Tip: 460.5, 564.7
    - Nose Right Alar Out Tip: 487.7, 560.0
    - Upper Lip Top: 476.0, 576.4
    - Upper Lip Bottom: 476.9, 580.9
    - Under Lip Top: 477.0, 584.2
    - Under Lip Bottom: 477.8, 590.2

Full JSON response for all faces:

[
  {
    "faceRectangle": {
      "width": 274,
      "height": 274,
      "left": 1143,
      "top": 742
    },
    "faceLandmarks": {
      "pupilLeft": {
        "x": 1193.5,
        "y": 823.7
      },
      "pupilRight": {
        "x": 1317.3,
        "y": 818.1
      },
      "noseTip": {
        "x": 1305.1,
        "y": 867.1
      },
      "mouthLeft": {
        "x": 1247.9,
        "y": 952.2
      },
      "mouthRight": {
        "x": 1340.3,
        "y": 947.7
      },
      "eyebrowLeftOuter": {
        "x": 1130.4,
        "y": 805.5
      },
      "eyebrowLeftInner": {
        "x": 1233.3,
        "y": 778.8
      },
      "eyeLeftOuter": {
        "x": 1175.3,
        "y": 827.5
      },
      "eyeLeftTop": {
        "x": 1200.0,
        "y": 814.9
      },
      "eyeLeftBottom": {
        "x": 1199.7,
        "y": 832.0
      },
      "eyeLeftInner": {
        "x": 1224.1,
        "y": 824.0
      },
      "eyebrowRightInner": {
        "x": 1298.4,
        "y": 779.7
      },
      "eyebrowRightOuter": {
        "x": 1365.6,
        "y": 777.8
      },
      "eyeRightInner": {
        "x": 1304.7,
        "y": 821.6
      },
      "eyeRightTop": {
        "x": 1324.3,
        "y": 810.4
      },
      "eyeRightBottom": {
        "x": 1324.6,
        "y": 827.2
      },
      "eyeRightOuter": {
        "x": 1344.3,
        "y": 820.4
      },
      "noseRootLeft": {
        "x": 1258.6,
        "y": 824.2
      },
      "noseRootRight": {
        "x": 1290.6,
        "y": 821.0
      },
      "noseLeftAlarTop": {
        "x": 1267.1,
        "y": 864.6
      },
      "noseRightAlarTop": {
        "x": 1317.8,
        "y": 853.8
      },
      "noseLeftAlarOutTip": {
        "x": 1257.5,
        "y": 889.7
      },
      "noseRightAlarOutTip": {
        "x": 1335.1,
        "y": 875.0
      },
      "upperLipTop": {
        "x": 1305.5,
        "y": 915.8
      },
      "upperLipBottom": {
        "x": 1306.2,
        "y": 929.0
      },
      "underLipTop": {
        "x": 1306.6,
        "y": 940.8
      },
      "underLipBottom": {
        "x": 1308.7,
        "y": 958.2
      }
    },
    "faceAttributes": {
      "headPose": {
        "roll": -5.3,
        "yaw": 17.7,
        "pitch": 16.5
      }
    }
  },
  {
    "faceRectangle": {
      "width": 99,
      "height": 99,
      "left": 422,
      "top": 508
    },
    "faceLandmarks": {
      "pupilLeft": {
        "x": 446.9,
        "y": 535.6
      },
      "pupilRight": {
        "x": 485.6,
        "y": 530.6
      },
      "noseTip": {
        "x": 476.9,
        "y": 560.6
      },
      "mouthLeft": {
        "x": 457.0,
        "y": 584.9
      },
      "mouthRight": {
        "x": 491.8,
        "y": 578.9
      },
      "eyebrowLeftOuter": {
        "x": 424.9,
        "y": 529.3
      },
      "eyebrowLeftInner": {
        "x": 457.2,
        "y": 521.6
      },
      "eyeLeftOuter": {
        "x": 440.3,
        "y": 537.7
      },
      "eyeLeftTop": {
        "x": 446.6,
        "y": 533.3
      },
      "eyeLeftBottom": {
        "x": 447.3,
        "y": 539.1
      },
      "eyeLeftInner": {
        "x": 453.9,
        "y": 535.7
      },
      "eyebrowRightInner": {
        "x": 476.5,
        "y": 519.5
      },
      "eyebrowRightOuter": {
        "x": 501.2,
        "y": 514.8
      },
      "eyeRightInner": {
        "x": 479.5,
        "y": 532.9
      },
      "eyeRightTop": {
        "x": 484.8,
        "y": 528.8
      },
      "eyeRightBottom": {
        "x": 485.9,
        "y": 533.6
      },
      "eyeRightOuter": {
        "x": 491.1,
        "y": 530.1
      },
      "noseRootLeft": {
        "x": 462.3,
        "y": 535.8
      },
      "noseRootRight": {
        "x": 474.3,
        "y": 534.0
      },
      "noseLeftAlarTop": {
        "x": 463.4,
        "y": 555.4
      },
      "noseRightAlarTop": {
        "x": 481.7,
        "y": 552.5
      },
      "noseLeftAlarOutTip": {
        "x": 460.5,
        "y": 564.7
      },
      "noseRightAlarOutTip": {
        "x": 487.7,
        "y": 560.0
      },
      "upperLipTop": {
        "x": 476.0,
        "y": 576.4
      },
      "upperLipBottom": {
        "x": 476.9,
        "y": 580.9
      },
      "underLipTop": {
        "x": 477.0,
        "y": 584.2
      },
      "underLipBottom": {
        "x": 477.8,
        "y": 590.2
      }
    },
    "faceAttributes": {
      "headPose": {
        "roll": -10.0,
        "yaw": 2.4,
        "pitch": -7.6
      }
    }
  }
]
'''