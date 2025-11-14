import speech_recognition


def robot_listen():
    robot_ear = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as mic:
        print("Ciel đang nghe...")
        robot_ear.adjust_for_ambient_noise(mic, duration=0.5)
        audio = robot_ear.listen(mic)
    try:
        you = robot_ear.recognize_google(audio, language = "vi-VN")
        print("You: " + you)
        return str.lower(you)
    except:
        you = "..."
        print("You: " + you)
        return 0


# robot_listen()

        # raw_data = audio.get_raw_data()
        # audio_data = numpy.frombuffer(raw_data, dtype = numpy.uint64)
        # sample_rate = audio.sample_rate
        # highpass_cutoff = 200
        # b,a = signal.butter(4, highpass_cutoff, fs = sample_rate, btype='highpass')
        # audio_data = signal.lfilter(b,a,audio_data)
        # lowpass_cutoff = 4000
        # b,a = signal.butter(4, lowpass_cutoff, fs = sample_rate, btype = 'lowpass')
        # audio_data = signal.lfilter(b,a,audio_data)
        # audio_bytes = bytes(audio_data)
        # processed_audio = speech_recognition.AudioData(audio_bytes, sample_rate, audio.sample_width)