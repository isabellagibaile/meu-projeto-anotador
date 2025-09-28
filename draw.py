import cv2
import json
import random

COLORS = {
    "fissura_revestimento_alvenaria": (255, 0, 0),
    "fissura_estrutural": (200, 0, 0),
    "umidade_ascendente": (0, 255, 255),
    "umidade_infiltracao": (0, 200, 200),
    "eflorescencia": (255, 255, 0),
    "perda_material": (128, 64, 0),
    "erosao_superficial": (160, 82, 45),
    "colonizacao_biologica": (0, 200, 0),
    "mancha_superficial": (200, 200, 200),
    "falha_junta": (128, 128, 128),
    "deslocamento_elemento": (255, 128, 0),
    "falha_pintura": (255, 0, 255),
    "destacamento_revestimento": (200, 0, 200),
    "corrosao_metal": (0, 0, 255)
}

def draw_overlay(image_path, json_data, output_path):
    img = cv2.imread(image_path)
    h, w, _ = img.shape

    for r in json_data["results"]:
        cls, bbox, sev = r["class"], r["bbox"], r["severity"]["level"]
        color = COLORS.get(cls, (random.randint(0,255), random.randint(0,255), random.randint(0,255)))
        x1, y1, x2, y2 = [int(b * w) if i % 2 == 0 else int(b * h) for i,b in enumerate(bbox)]
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        label = f"{cls} ({sev})"
        cv2.putText(img, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

    cv2.imwrite(output_path, img)
    return output_path
