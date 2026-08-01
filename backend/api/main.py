from fastapi import FastAPI, UploadFile, File
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
from rembg import remove, new_session
from PIL import Image
import io

app = FastAPI()

# ---- ADD CORS MIDDLEWARE CONFIGURATION ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows requests from any frontend port (like 5500)
    allow_credentials=True,
    allow_methods=["*"],  # Allows POST, GET, OPTIONS, etc.
    allow_headers=["*"],  # Allows all communication headers
)
# -------------------------------------------

model_session = new_session("u2net")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/remove-bg")
async def remove_bg(file: UploadFile = File(...)):
  image_bytes = await file.read()
  image = Image.open(io.BytesIO(image_bytes))

  output = remove(image, session=model_session)

  buffer = io.BytesIO()
  output.save(buffer, format="PNG")
  buffer.seek(0)

  return Response(content=buffer.getvalue(), media_type=("image/png"))