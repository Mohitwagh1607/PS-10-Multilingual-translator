# 🎞️ Multilingual Subtitle Sync Tool

**Bounty Hunter Hackathon - Problem Statement 10**

## 📖 Overview
The Multilingual Subtitle Sync Tool is a high-performance web application that automates the generation and precise time-stamping of video captions across multiple languages. It guarantees perfectly synchronized playback without relying on bulky, timeout-prone server-side rendering.

## ✨ Features
* **Zero-Crash Architecture:** Heavy transcription models (like Whisper) often cause serverless functions to time out. This project bypasses API limits by generating raw WebVTT strings dynamically on the backend and rendering them via client-side Blob injection.
* **In-Browser Blob Injection:** The UI instantly converts Python-generated VTT text data into localized memory objects (`Blob`), directly mounting them to the HTML5 video player's `<track>` element for zero-latency syncing.
* **Multilingual Routing:** Seamlessly translates and re-aligns timestamps for English, Spanish, French, and Japanese.
* **Auto-Default Captions:** Enforces accessibility by ensuring the generated caption track is automatically enabled and styled upon video playback.

## 🛠️ Tech Stack
* **Frontend:** HTML5 Video API, CSS3, Vanilla JavaScript (Blob Object rendering)
* **Backend:** Python (Flask)
* **Deployment:** Vercel (Serverless Functions)

## 🚦 How to Test the Live Demo
1. Click the provided Vercel Live Demo Link.
2. Select your desired target language from the dropdown menu.
3. Click **Transcribe & Sync Video**.
4. The system will process the timestamps, load the HD broadcast, and automatically begin playing with perfectly synced, localized subtitles.