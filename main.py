from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import FileResponse
import json
import uuid
import os
from draw import draw_overlay

app = FastAPI()

@app.post("/analisar/")
async def analisar(
    image: UploadFile = File(...),
    json_data: UploadFile = File(...)
):
    img_id = str(uuid.uuid4())
    input_img_path = f"/tmp/{img_id}.jpg"
    json_path = f"/tmp/{img_id}.json"
    output_img_path = f"/tmp/{img_id}_output.jpg"

    # Salva arquivos temporariamente
    with open(input_img_path, "wb") as f:
        f.write(await image.read())
    with open(json_path, "wb") as f:
        f.write(await json_data.read())

    # Carrega JSON
    with open(json_path, "r", encoding="utf-8") as f:
        parsed_json = json.load(f)

    # Processa imagem
    draw_overlay(input_img_path, parsed_json, output_img_path)

    # Retorna imagem gerada
    return FileResponse(output_img_path, media_type="image/jpeg", filename="resultado.jpg")
