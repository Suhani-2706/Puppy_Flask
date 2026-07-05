import os
from PIL import Image
from flask import url_for,current_app

def add_profile_pic(pic_upload, username):

    filename=pic_upload.filename
    #get the filename and separate the extension using split and getting the last value

    ext_type=filename.split('.')[-1]

    #store as username.ext_tyoe in the db for uniqueness
    storage_filename = str(username) + '.' + ext_type

    filepath = os.path.join(current_app.root_path,'static\profile_pics',storage_filename)
    #go in the root path of this app, and go in static folder where all images are stored
    # and then store this image

    #output_size = (200,200) #specify a pixel size for storage
    pic=Image.open(pic_upload) #opens the provided image and displays it to the viewer, like expanding profile pic for view
    pic = pic.resize((200, 200), Image.Resampling.LANCZOS) #squeeze to desired size
    pic.save(filepath)

    return storage_filename