from pydub import AudioSegment
sound = AudioSegment.from_mp3("arabic_test_2.mp3")
sound.export("arabic_test_2.wav", format="wav")
