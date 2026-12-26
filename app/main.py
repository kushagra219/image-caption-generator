from flask import Flask, request
from flask_uploads import UploadSet, configure_uploads, IMAGES
from flask import render_template
from app.utils import caption

app = Flask(__name__)

photos = UploadSet('photos', IMAGES)
path1 = 'app/static/img'
path2 = 'static/img'
app.config['UPLOADED_PHOTOS_DEST'] = 'app/static/img'
configure_uploads(app, photos)


@app.route("/", methods=["GET"])
def homepage():
    return render_template('homepage.html')


@app.route("/upload", methods=["GET", "POST"])
def upload():
    description = None
    p1 = None
    p2 = None
    if request.method == "POST" and 'photo' in request.files:
        filename = photos.save(request.files['photo'])
        p1 = path1 + '/' + filename
        p2 = path2 + '/' + filename
        description = caption(p1)
    return render_template('upload.html', cp=description, src=p2)


@app.route('/model', methods=["GET"])
def model_page():
    return render_template('model_page.html')
