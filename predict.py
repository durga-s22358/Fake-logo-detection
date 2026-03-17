# -*- coding: utf-8 -*-
import os

import tensorflow as tf

classifierLoad = tf.keras.models.load_model('fmodel.h5')
import numpy as np
from keras.preprocessing import image


def predict(img_):
    test_image = image.load_img(img_, target_size=(200, 200))
    test_image = np.expand_dims(test_image, axis=0)
    result = classifierLoad.predict(test_image)
    print(result)
    if result[0][0] == 1:
        return ["selected image is fake logo"," "]
    elif result[0][1] == 1:
        return ["selected image is genuien logo"," "]
    
    #if result[0][0] == 1:
    #    return ["Cancer"," "]
    #elif result[0][1] == 1:
    #    return ["Normal"," "]
   


