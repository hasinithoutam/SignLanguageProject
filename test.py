import mediapipe as mp
import numpy as np
import os

#mp_hands = mp.solutions.hands
#print("MediaPipe is working!")
DATA_PATH = 'MP_Data'  # change this if your folder has a different name
actions = ['hello', 'thanks', 'iloveyou']  # change to YOUR actual action names

res = np.load(
    os.path.join(DATA_PATH, actions[0], '0', '0.npy'),
    allow_pickle=True
)
print(res.flatten().shape)