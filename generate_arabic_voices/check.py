from pydub import AudioSegment

audio = AudioSegment.from_wav("arabic_test.wav")
audio = audio.set_frame_rate(16000).set_channels(1)
audio.export("arabic_test_16k_mono.wav", format="wav")