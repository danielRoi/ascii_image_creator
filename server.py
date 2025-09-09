from flask import Flask, request, render_template

import ascii

app = Flask(__name__)
app.secret_key = "sesdsd"
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/upload', methods=["POST", "GET"])
def upload_file():
    if 'image' not in request.files:
        return 'No file part'

    file = request.files['image']
    resolution = request.form['resolution']
    if resolution != "":
        resolution = int(resolution)
    else:
        resolution = 500
    brightness_offset = float(request.form['brightness'])
    if file.filename == '':
        return 'No selected file'

    # Save the file to a desired location on the server
    if file:
        filename = file.filename
        file.save(fr"images/{filename}")
        font_size = 6 - (resolution // 100)  # when resolution is 500, font is 1, when its 100 font is 5
        return render_template("art.html", art=ascii.get_ascii_art(fr"images/{filename}", resolution=resolution, offset=brightness_offset), font_size=font_size)
    return ""


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=133)
