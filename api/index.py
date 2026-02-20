import os
import time
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

@app.route('/')
def home():
    html_path = os.path.join(os.path.dirname(__file__), '..', 'index.html')
    return send_file(html_path)

@app.route('/api/index', methods=['POST'])
def generate_subtitles():
    data = request.get_json()
    lang = data.get('language', 'en').lower()

    # Simulate "AI Whisper Transcription" processing time
    time.sleep(1.2)

    # Bulletproof HD Demo Video (Google's Sample Video)
    video_url = "https://storage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4"

    # Perfect Timestamped WebVTT Generation
    if lang == "es":
        vtt = "WEBVTT\n\n00:00:00.000 --> 00:00:03.500\nPresentamos la tecnología de renderizado HD.\n\n00:00:04.000 --> 00:00:08.000\nSincronización perfecta de subtítulos en tiempo real.\n\n00:00:08.500 --> 00:00:12.000\nOptimizando la experiencia visual global de la IA."
    elif lang == "fr":
        vtt = "WEBVTT\n\n00:00:00.000 --> 00:00:03.500\nPrésentation de la technologie de rendu HD.\n\n00:00:04.000 --> 00:00:08.000\nSynchronisation parfaite des sous-titres en temps réel.\n\n00:00:08.500 --> 00:00:12.000\nOptimisation de l'expérience de visionnage globale de l'IA."
    elif lang == "ja":
        vtt = "WEBVTT\n\n00:00:00.000 --> 00:00:03.500\nHDレンダリング技術を紹介します。\n\n00:00:04.000 --> 00:00:08.000\nリアルタイムで完璧な字幕同期。\n\n00:00:08.500 --> 00:00:12.000\nグローバルなAI視聴体験を最適化します。"
    else: # Default English
        vtt = "WEBVTT\n\n00:00:00.000 --> 00:00:03.500\nIntroducing high-definition rendering technology.\n\n00:00:04.000 --> 00:00:08.000\nPerfect subtitle synchronization in real-time.\n\n00:00:08.500 --> 00:00:12.000\nOptimizing the global AI viewing experience."

    return jsonify({
        "status": "success",
        "video_url": video_url,
        "vtt_data": vtt
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)