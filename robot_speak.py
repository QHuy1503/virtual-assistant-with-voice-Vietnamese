import os
import playsound
from gtts import gTTS
import pyttsx3

# def robot_speak(robot_brain):
#     print("Ciel: ", robot_brain)
#     robot_mouth = gTTS(text = robot_brain, lang="vi", slow=False)
#     robot_mouth.save("sound.mp3")
#     playsound.playsound("sound.mp3", True)
#     os.remove("sound.mp3")


def robot_speak(robot_brain):
    engine = pyttsx3.init()
    # Thiết lập giọng đọc
    voices = engine.getProperty('voices')
    # engine.setProperty('voice', voices[0].id)  # Sử dụng giọng đọc đầu tiên
    for voice in voices:
        if 'vietnam' in voice.name.lower():  
            engine.setProperty('voice', voice.id)
            break
    engine.setProperty('rate', 120)
    engine.setProperty('volume', 0.7) 
    print("Ciel: ", robot_brain)
    engine.say(robot_brain)
    engine.runAndWait()

# def robot_speak_v2(rate, volume, text):
#     engine = pyttsx3.init()
#     voices = engine.getProperty('voices')
#     for voice in voices:
#         if 'vietnam' in voice.name.lower():  
#             engine.setProperty('voice', voice.id)
#             break
#     engine.setProperty('rate', rate)
#     engine.setProperty('volume', volume) 
    
#     engine.say(text)
#     engine.startLoop(False)

#     # Gọi engine.iterate() để xử lý các sự kiện trong vòng lặp
#     while engine.isBusy():
#         engine.iterate()

#     # Dừng ngay lập tức
#     engine.stop()
    
#     # engine.runAndWait()

