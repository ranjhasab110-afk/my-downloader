from flask import Flask, request, render_template_string
import yt_dlp

app = Flask(__name__)

# ویب سائٹ کا سادہ اور خوبصورت ڈیزائن
HTML = '''
<!DOCTYPE html>
<html dir="rtl">
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Video & Audio Downloader</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; text-align: center; padding: 20px; }
        .card { background: white; padding: 20px; border-radius: 15px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); max-width: 400px; margin: auto; }
        input { width: 90%; padding: 12px; margin: 10px 0; border: 1px solid #ddd; border-radius: 8px; }
        select { width: 96%; padding: 10px; margin-bottom: 20px; border-radius: 8px; }
        button { background: #075e54; color: white; border: none; padding: 12px; border-radius: 8px; width: 100%; font-size: 16px; cursor: pointer; }
    </style>
</head>
<body>
    <div class="card">
        <h2>ڈاؤن لوڈر 🚀</h2>
        <form method="POST">
            <input type="text" name="url" placeholder="لنک یہاں پیسٹ کریں..." required>
            <select name="format">
                <option value="video">HD ویڈیو (No Watermark)</option>
                <option value="audio">ایم پی تھری (MP3 Audio)</option>
            </select>
            <button type="submit">ڈاؤن لوڈ کریں</button>
        </form>
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        url = request.form['url']
        fmt = request.form['format']
        
        # ڈاؤن لوڈ پاتھ (آپ کا موبائل ڈاؤن لوڈ فولڈر)
        opts = {'outtmpl': '/sdcard/Download/%(title)s.%(ext)s'}
        
        if fmt == 'audio':
            opts['format'] = 'bestaudio/best'
            opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        else:
            opts['format'] = 'bestvideo+bestaudio/best'

        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([url])
            return "<h3>کامیابی! فائل آپ کے Download فولڈر میں سیو ہو گئی ہے۔</h3><a href='/'>واپس جائیں</a>"
        except Exception as e:
            return f"<h3>خرابی: {str(e)}</h3><a href='/'>دوبارہ کوشش کریں</a>"

    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

