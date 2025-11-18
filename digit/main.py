import io
import pickle

import numpy as np
import PIL.Image
import PIL.ImageOps

from fastapi import FastAPI,File,UploadFile
from fastapi.middleware.cors import CORSMiddleware

with open('mnist_model.pkl','rb') as f:
    model=pickle.load(f)
    
    
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

