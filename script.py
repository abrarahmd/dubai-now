import whisper

print("Loading model...")
model = whisper.load_model("medium") 
print("Model loaded.")

print("Transcribing + Translating...")
result = model.transcribe("arabic_test_2.wav", task="translate") 
print("Done!")

print("English translation:", result["text"])
