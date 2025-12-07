import cv2 as cv
import mediapipe as mp
import pyautogui as py
import math
import numpy as np

mp_draw=mp.solutions.drawing_utils
mp_hands=mp.solutions.hands

hands=mp_hands.Hands(
  static_image_mode=False,       
  max_num_hands=2,              
  min_detection_confidence=0.7, 
  min_tracking_confidence=0.5 
)

video=cv.VideoCapture(0)

prev_volume=0

while True:
  isTrue,frame=video.read()

  if not isTrue:
    break

  frame=cv.flip(frame,1)
  frame=cv.cvtColor(frame,cv.COLOR_BGR2RGB)
  frame_height, frame_width, _ = frame.shape

  result=hands.process(frame)

  if result.multi_hand_landmarks:
    for hand_landmarks in result.multi_hand_landmarks:

      index_tip=hand_landmarks.landmark[8]
      index_x=int(index_tip.x*frame_width)
      index_y=int(index_tip.y*frame_height)
      cv.circle(frame,(index_x,index_y),15,(0, 0, 255))

      thumb_tip=hand_landmarks.landmark[4]
      thumb_x=int(thumb_tip.x*frame_width)
      thumb_y=int(thumb_tip.y*frame_height)
      cv.circle(frame,(thumb_x,thumb_y),15,(0, 0, 255))

      part_x=index_tip.x-thumb_tip.x
      part_y=index_tip.y-thumb_tip.y

      distance=math.sqrt(part_x**2+part_y**2)

      min_distance=0.026
      max_distance=0.530

      volume_percent = np.interp(distance, [min_distance, max_distance], [0, 100])

      target_volume=int(volume_percent)
      current_volume = prev_volume

      if abs(target_volume - prev_volume) > 5:
        if target_volume > current_volume:
          for _ in range(target_volume - current_volume):
            py.press('volumeup')
        elif target_volume < current_volume:
          for _ in range(current_volume - target_volume):
            py.press('volumedown')

        prev_volume=target_volume

      cv.rectangle(frame, (50, 150), (85, 400), (0,0,0), 3)  
      cv.rectangle(frame, (50, int(400 - (volume_percent*2.5))), (85,400), (0,0,255), cv.FILLED) 

      mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

  frame=cv.cvtColor(frame,cv.COLOR_RGB2BGR)
  cv.imshow('Volume controller',frame)

  key=cv.waitKey(20)

  if key==ord('q'):
    break

video.release()
cv.destroyAllWindows()