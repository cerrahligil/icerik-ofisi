import sys
import mediapipe as mp, numpy as np, subprocess, json, math
from mediapipe.tasks.python import vision, BaseOptions
opt=vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='face_landmarker.task'),
    output_facial_transformation_matrixes=True,output_face_blendshapes=True,running_mode=vision.RunningMode.VIDEO,num_faces=1)
lm=vision.FaceLandmarker.create_from_options(opt)
W,H=540,960
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',(sys.argv[1] if len(sys.argv)>1 else 'cut.mp4'),'-vf','fps=10,scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[];i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    img=mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(b,np.uint8).reshape(H,W,3))
    r=lm.detect_for_video(img,int(i*100))
    t=i/10
    if r.face_landmarks:
        L=r.face_landmarks[0]; M=np.array(r.facial_transformation_matrixes[0])
        yaw=math.degrees(math.atan2(-M[2,0],math.hypot(M[2,1],M[2,2]))); pitch=math.degrees(math.atan2(M[2,1],M[2,2]))
        # iris ratio: right eye (33 outer,133 inner, iris 468), left eye (263 outer,362 inner, iris 473)
        def ratio(o,inn,ir):
            return (L[ir].x-L[o].x)/(L[inn].x-L[o].x+1e-9)
        ir=(ratio(33,133,468)+ (1-ratio(263,362,473)))/2
        B={c.category_name:c.score for c in r.face_blendshapes[0]}; out.append([t,round(yaw,1),round(pitch,1),round(ir,3),round(max(B['eyeLookOutLeft'],B['eyeLookInRight']),2),round(max(B['eyeLookInLeft'],B['eyeLookOutRight']),2),round((B['eyeBlinkLeft']+B['eyeBlinkRight'])/2,2),round(max(B['eyeLookDownLeft'],B['eyeLookDownRight']),2)])
    else: out.append([t,None,None,None])
    i+=1
json.dump(out,open('gaze.json','w'))
print(len(out))
