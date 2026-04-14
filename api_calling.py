import os, io
from dotenv import load_dotenv
from google import genai
from gtts import gTTS

load_dotenv()

API_KEY= os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


#note generator
def note_generator(images):
    prompt = """Summarize the picture in note format at max 100 words.
    make sure to add necessary markdown to differentiate section.
    """
    
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt],
    )

    return response.text

def audio_transcription(prompt):
    speech = gTTS(prompt, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(images, difficulty):
    prompt = f"Generate 3 quizzes based on the {difficulty}. Make sure to add markdown to differentiate the options. Add correct answers too after the quiz."
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    
    return response.text