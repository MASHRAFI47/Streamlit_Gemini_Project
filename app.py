import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image
from gtts import gTTS

#title
st.header("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and quizzes")
st.divider()

#sidebar
with st.sidebar:
    st.header("Controls")
    
    #image
    images = st.file_uploader(
        "Upload the photos of your notes",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
        )
    
    if images:
        # pil_images = []
        
        # for img in images:
        #     pil_img = Image.open(img)
        #     pil_images.append(pil_img)
            
        pil_images = [Image.open(img) for img in images]
        
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Upload images")
            cols = st.columns(len(images))
            
            for i, img in enumerate(images):
                with cols[i]:
                    st.image(img)
                    
    #difficulty
    selected_difficulty = st.selectbox(
        "Enter the difficulty of the quiz",
        ('Easy', 'Medium', 'Hard'),
        index=None
    )
    
    # if selected_difficulty:
    #     st.markdown(f"You selected **:red[{selected_difficulty}]** as difficulty for the quiz")
    # else:
    #     st.error("Please select the difficulty")
        
    button = st.button("Generate", type="primary")
    

if button:
    if not images:
        st.error("Please upload at least 1 image")
    if not selected_difficulty:
        st.error("Please select the difficulty")

    if images and selected_difficulty:
        #note
        with st.container(border=True):
            st.subheader("Notes")
            
            #API CALL
            with st.spinner("AI is generating notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)
        
        
        #audio transcript
        with st.container(border=True):
            st.subheader("Audio Transcription")
            
            #clearing generated notes text markdown
            generated_notes = generated_notes.replace("#", "")
            generated_notes = generated_notes.replace("*", "")
            generated_notes = generated_notes.replace("-", "")
            generated_notes = generated_notes.replace("`", "")
            
            #API CALL
            with st.spinner("AI is generating audio transcript for you"):
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)
            
            
        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz {selected_difficulty} Difficulty")
            
            #API CALL
            with st.spinner("AI is generating your quiz content"):
                generate_quiz = quiz_generator(pil_images, selected_difficulty)
                st.markdown(generate_quiz)