from scipy.spatial.distance import euclidean, cityblock, hamming
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from PIL import Image
from io import BytesIO
import numpy as np
import main
import base64
import cv2

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can specify your web app's URL here
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

x_extracted = np.load('x_extracted.npy', allow_pickle=True, mmap_mode='r')



def get_top_matches(image, database_images, top_k=10):
    db_features = x_extracted.reshape((-1, np.prod(x_extracted.shape[1:])))
    features = main.extract_features_2(image)
    features = features.flatten()

    similarities = []
    for i, db_image in enumerate(database_images):
        similarity = hamming(features, db_features[i])
        similarities.append((db_image, similarity))

    similarities.sort(key=lambda x: x[1])
    top_matches = similarities[:top_k]

    top_match_images = [Image.fromarray(np.array(match[0])) for match in top_matches]
    return top_match_images


@app.post("/match")
async def match_image(file: UploadFile = File(...)):
    contents = await file.read()
    np_arr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    top_match_images = get_top_matches(image, x_extracted)

    # Convert images to base64
    top_match_images_base64 = []
    for img in top_match_images:
        buffer = BytesIO()
        img.save(buffer, format="JPEG")
        img_str = base64.b64encode(buffer.getvalue()).decode('utf-8')
        top_match_images_base64.append(img_str)

    return JSONResponse(content={"matches": top_match_images_base64})



if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)