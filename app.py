import streamlit as st
import os
from google import genai

# 1. पेज का टाइटल और लेआउट सेट करें
st.set_page_config(page_title="AI Viral Script Generator", page_icon="🎬", layout="centered")

st.title("🎬 AI YouTube Viral Script Generator")
st.write("अपने YouTube Shorts या वीडियोस के लिए हाई-रिटेंशन इमोशनल स्क्रिप्ट्स जनरेट करें।")

# 2. यूज़र्स के लिए API Key इनपुट करने का सुरक्षित तरीका (या क्लाउड से लेना)
# हम इसे क्लाउड के Secrets मैनेजमेंट से जोड़ेंगे ताकि आपकी Key सेफ रहे
api_key = os.environ.get("GEMINI_API_KEY") or st.sidebar.text_input("Gemini API Key डालें:", type="password")

if not api_key:
    st.warning("⚠️ आगे बढ़ने के लिए कृपया अपनी Gemini API Key डालें (या इसे Cloud Secrets में सेट करें)।")
else:
    # क्लाइंट इनिशियलाइज़ करें
    client = genai.Client(api_key=api_key)
    MODEL_ID = 'gemini-2.5-flash'

    # 3. यूजर इंटरफेस फॉर्म
    with st.form("script_form"):
        topic = st.text_input("वीडियो का टॉपिक या थीम लिखें:", placeholder="उदा: पिता का त्याग, सच्ची दोस्ती में धोखा...")
        
        duration = st.selectbox("वीडियो की अवधि (Duration):", ["30 Seconds (Shorts)", "50 Seconds (Shorts)", "2 Minutes (Long Video)"])
        
        submitted = st.form_submit_button("वायरल स्क्रिप्ट जनरेट करें 🚀")

    if submitted:
        if not topic:
            st.error("कृपया कोई टॉपिक जरूर लिखें!")
        else:
            with st.spinner("🧠 हमारे एआई एजेंट्स रिसर्च और स्क्रिप्टिंग पर काम कर रहे हैं... कृपया रुकें।"):
                try:
                    # स्टेप ए: ट्रेंड रिसर्च
                    research_prompt = f"""
                    आप एक YouTube Trend Researcher हैं।
                    थीम: '{topic}' पर एक बहुत ही भावुक (Emotionally touching) कहानी का कांसेप्ट तैयार करें जो आज के युवाओं से जुड़ सके।
                    आउटपुट में सिर्फ एक पैराग्राफ का कोर कांसेप्ट और 3 मुख्य इमोशनल पॉइंट्स होने चाहिए।
                    """
                    research_response = client.models.generate_content(model=MODEL_ID, contents=research_prompt)
                    research_output = research_response.text

                    # स्टेप बी: स्क्रिप्ट राइटिंग
                    writer_prompt = f"""
                    आप एक Viral YouTube Script Writer और मास्टर स्टोरीटेलर हैं।
                    आपको इस रिसर्च कांसेप्ट पर {duration} की एक YouTube स्क्रिप्ट लिखनी है।

                    रिसर्च कांसेप्ट:
                    {research_output}

                    नियम:
                    1. स्क्रिप्ट पूरी तरह से हिंदी (Hindi text/Hinglish) में होनी चाहिए।
                    2. शुरुआत में एक खतरनाक और सस्पेंस से भरा हुक (Hook) होना चाहिए।
                    3. बीच में इमोशनल ड्रामा और अंत में एक गहरा सबक (Climax) हो।
                    4. वीडियो एडिटर के लिए विजुअल्स और बैकग्राउंड म्यूजिक के निर्देश ब्रैकेट [] में लिखें।
                    """
                    script_response = client.models.generate_content(model=MODEL_ID, contents=writer_prompt)
                    
                    # स्क्रीन पर रिजल्ट दिखाना
                    st.success("🎉 आपकी स्क्रिप्ट तैयार है!")
                    st.subheader("📝 जनरेट की गई स्क्रिप्ट:")
                    st.markdown(script_response.text)
                    
                except Exception as e:
                    st.error(f"एक एरर आया: {e}")

st.markdown("---")
st.caption("Developed with ❤️ for Content Creators | Powered by Gemini 2.5")
