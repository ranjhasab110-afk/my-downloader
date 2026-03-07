from flask import Flask, request, render_template_string
import yt_dlp
import os
import subprocess

app = Flask(__name__)
DOWNLOAD_PATH = '/sdcard/Download/Ranjha_Downloads/'

if not os.path.exists(DOWNLOAD_PATH):
    os.makedirs(DOWNLOAD_PATH, exist_ok=True)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Ranjha Downloader</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { text-align:center; font-family:sans-serif; background-color:#f0f2f5; padding-top:50px; }
        .container { background:white; display:inline-block; padding:30px; border-radius:15px; box-shadow:0 4px 15px rgba(0,0,0,0.2); width:90%; max-width:400px; }
        input { width:100%; padding:12px; margin:10px 0; border:1px solid #ddd; border-radius:8px; box-sizing: border-box; }
        .btn-vid { background:#1877f2; color:white; padding:12px; border:none; border-radius:8px; width:100%; cursor:pointer; font-weight:bold; margin-bottom:10px; }
        .btn-aud { background:#28a745; color:white; padding:12px; border:none; border-radius:8px; width:100%; cursor:pointer; font-weight:bold; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Ranjha Downloader</h2>
        <form method="POST">
            <input type="text" name="url" placeholder="Paste Link Here" required>
            <button type="submit" name="type" value="video" class="btn-vid">Download Video (MP4)</button>
            <button type="submit" name="type" value="audio" class="btn-aud">Download Audio (MP3)</button>
        </form>
        {% if message %}<p style="color:#1d65c1; margin-top:20px;"><b>{{ message }}</b></p>{% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    if request.method == 'POST':
        url = request.form.get('url')
        dtype = request.form.get('type')
        if url:
            try:
                if dtype == 'audio':
                    ydl_opts = {
                        'format': 'bestaudio/best',
                        'outtmpl': f'{DOWNLOAD_PATH}%(title).20s.%(ext)s',
                        'postprocessors': [{
                            'key': 'FFmpegExtractAudio',
                            'preferredcodec': 'mp3',
                            'preferredquality': '192',
                        }],
                    }
                else:
                    ydl_opts = {
                        'format': 'bestvideo+bestaudio/best',
                        'outtmpl': f'{DOWNLOAD_PATH}%(title).20s.%(ext)s',
                    }
                
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([url])
                message = f"کامیابی! {dtype} ڈاؤن لوڈ ہو گئی ہے۔"
            except Exception as e:
                message = f"Error: {str(e)}"
    return render_template_string(HTML_TEMPLATE, message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

