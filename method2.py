import cv2 as cv
import mediapipe as mp
import pyautogui as py

mp_draw=mp.solutions.drawing_utils
mp_hands=mp.solutions.hands

hands=mp_hands.Hands(
  static_image_mode=False,       
  max_num_hands=2,              
  min_detection_confidence=0.7, 
  min_tracking_confidence=0.5 
)

video=cv.VideoCapture(0)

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

      if index_tip.y<thumb_tip.y: # lower the y coordinate higher the point on screen
        py.press('volumeup')
      elif index_tip.y>thumb_tip.y:
        py.press('volumedown')

      mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

  frame=cv.cvtColor(frame,cv.COLOR_RGB2BGR)
  cv.imshow('Volume controller',frame)

  key=cv.waitKey(20)

  if key==ord('q'):
    break

video.release()
cv.destroyAllWindows()