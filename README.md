# Gemini Pro Streamlit Chatbot 🤖✨

A premium, highly-interactive web application built with Streamlit that serves as a modern interface for Google's Gemini 2.5 AI.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)

## ✨ Features

- **Google Gemini 2.5 Integration**: Leverages the blazing-fast and highly capable `gemini-2.5-flash` model.
- **State-of-the-Art UI**: Custom CSS injection provides a sleek dark-slate background with a vibrant Fuchsia radial gradient.
- **Glassmorphism Design**: Frosted glass chat bubbles and input fields with subtle hover animations.
- **Interactive Chat Memory**: Remembers the context of your conversation using Streamlit's session state.

## 🚀 Quick Start

### 1. Install Dependencies
Make sure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
You will need a Google API key from [Google AI Studio](https://aistudio.google.com/app/apikey). 
Create a `.env` file in the root directory (this is ignored by Git for your safety) and add your key:
```env
GOOGLE_API_KEY="your_api_key_here"
```

### 3. Run the App
Start the Streamlit server:
```bash
streamlit run main.py
```
The application will be available at `http://localhost:8501`.

## 🌐 Deploying to Streamlit Community Cloud

1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Connect your GitHub and select this repository.
4. Go to **Advanced Settings** before deploying, and paste your `GOOGLE_API_KEY` into the Secrets section.
5. Deploy!
