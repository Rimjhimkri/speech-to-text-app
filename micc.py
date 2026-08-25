#pip install pyaudio
#pip install SpeechRecognition
import speech_recognition as sr
def xyz():
     r=sr.Recognizer()
     print('Speak Anything :')
     with sr.Microphone()as source:
          
          ad=r.record(source,duration=5)
          text=r.recognize_google(ad)
          print(text)
     
     
