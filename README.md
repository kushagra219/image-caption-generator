# Image caption generator

A Flask web app that writes a caption for an image you upload.

![Model diagram](app/static/images/model.svg)

## How it works

1. A pretrained VGG-16 network turns the image into a feature vector.
2. An LSTM network reads the caption written so far.
3. The two are added together to predict the next word, and this repeats until the caption ends or reaches 34 words.

The captioning model was trained on the [Flickr 8K dataset](https://www.kaggle.com/adityajn105/flickr8k), which isn't included here. With only 8,000 training images, it does best on everyday outdoor scenes and is often wrong on others.

## Run it

You need Python 3.8.

```shell
pip install -r requirements.txt
flask run
```

Then open http://127.0.0.1:5000/. The first caption takes longer, because Keras downloads the VGG-16 weights (about 550 MB).
