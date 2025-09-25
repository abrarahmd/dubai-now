from gtts import gTTS

text = "مرحباً؟ كيف حالك؟ أريد معرفة إجراءات تسجيل السيارة في دبي."
tts = gTTS(text=text, lang="ar")
tts.save("arabic_test_2.mp3")
