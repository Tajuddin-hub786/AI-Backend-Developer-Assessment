from fastapi import FastAPI, UploadFile, File
import fitz
import os

app = FastAPI()

UPLOAD_FOLDER = "uploads"
IMAGE_FOLDER = "images"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(IMAGE_FOLDER, exist_ok=True)

shapes = []

@app.get("/")
def home():
    return {"message": "AI Backend Assessment"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    pdf_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(pdf_path, "wb") as f:
        f.write(await file.read())

    pdf = fitz.open(pdf_path)

    for page_num in range(len(pdf)):
        page = pdf.load_page(page_num)

        pix = page.get_pixmap()

        image_path = os.path.join(
            IMAGE_FOLDER,
            f"page_{page_num+1}.png"
        )

        pix.save(image_path)

    pdf.close()

    return {"message": "PDF converted successfully"}

@app.post("/shape")
def create_shape(shape: dict):

    shape["id"] = len(shapes) + 1
    shapes.append(shape)

    return shape

@app.get("/shapes")
def get_shapes():
    return shapes