# import streamlit as st
# import whisper
# import tempfile
# import os

# from gtts import gTTS
# from langchain_groq import ChatGroq
# from st_audiorec import st_audiorec


# # PAGE CONFIG

# st.set_page_config(
#     page_title="Voice AI Assistant",
#     page_icon="🎤"
# )

# st.title("🎤 Live Voice AI Assistant (Like Mini Siri)")
# st.write("Speak directly → AI replies in voice")


# # LOAD MODELS

# @st.cache_resource
# def load_whisper():
#     return whisper.load_model("base")

# whisper_model = load_whisper()


# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     api_key=st.secrets["GROQ_API_KEY"]
# )


# # FUNCTIONS

# # Speech → Text
# def speech_to_text(audio_path):
#     result = whisper_model.transcribe(audio_path)
#     return result["text"]


# # Ask AI
# def ask_ai(question):
#     response = llm.invoke(question)
#     return response.content


# # Text → Speech
# def text_to_speech(text):
#     tts = gTTS(text=text, lang="en")

#     temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
#     tts.save(temp_audio.name)

#     return temp_audio.name


# # UI

# st.subheader("🎙️ Speak Now")

# wav_audio_data = st_audiorec()


# if wav_audio_data is not None:

#     st.success("Voice Recorded ✅")

#     # Save recorded audio
#     temp_audio_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")

#     with open(temp_audio_file.name, "wb") as f:
#         f.write(wav_audio_data)


  
#     # SPEECH → TEXT
   
#     with st.spinner("Listening..."):
#         user_text = speech_to_text(temp_audio_file.name)

#     st.subheader("🧑 You Said:")
#     st.write(user_text)

#     # AI RESPONSE

#     with st.spinner("Thinking..."):
#         answer = ask_ai(user_text)

#     st.subheader("🤖 AI Answer:")
#     st.write(answer)


#     # TEXT → SPEECH
 
#     with st.spinner("Speaking..."):
#         audio_path = text_to_speech(answer)

#     st.audio(audio_path)

#     # CLEAN FILES

#    # os.remove(temp_audio_file.name)

import streamlit as st
import tempfile
import os

import speech_recognition as sr
from gtts import gTTS

from langchain_groq import ChatGroq
from st_audiorec import st_audiorec


# PAGE CONFIG

st.set_page_config(
    page_title="Voice AI Assistant",
    page_icon="🎤"
)

st.title("🎤 Voice AI Assistant (Like mini Siri)")
st.write("Speak → AI → Voice Reply")


# LLM


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=st.secrets["GROQ_API_KEY"]
)


# FUNCTIONS


# Speech → Text (Google API)
def speech_to_text(audio_path):

    r = sr.Recognizer()

    with sr.AudioFile(audio_path) as source:
        audio = r.record(source)

    text = r.recognize_google(audio)

    return text


# Ask AI
def ask_ai(text):

    res = llm.invoke(text)

    return res.content


# Text → Speech
def text_to_speech(text):

    tts = gTTS(text=text, lang="en")

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")

    tts.save(temp.name)

    return temp.name

# UI

st.subheader("🎙️ Speak Now")

wav_audio = st_audiorec()


if wav_audio is not None:

    st.success("Recording Complete ✅")

    # Save temp wav
    temp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")

    with open(temp_wav.name, "wb") as f:
        f.write(wav_audio)


    # ---------------------------
    # SPEECH → TEXT
    # ---------------------------
    try:
        with st.spinner("Listening..."):
            user_text = speech_to_text(temp_wav.name)

        st.subheader("🧑 You Said:")
        st.write(user_text)

    except:
        st.error("Could not understand audio. Please speak clearly.")
        st.stop()


    # AI

    with st.spinner("Thinking..."):
        answer = ask_ai(user_text)

    st.subheader("🤖 AI Says:")
    st.write(answer)


    # VOICE

    with st.spinner("Speaking..."):
        audio_path = text_to_speech(answer)

    st.audio(audio_path)
