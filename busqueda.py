import torch
import numpy as np
import faiss
from transformers import CLIPModel, CLIPProcessor, BlipProcessor, BlipForConditionalGeneration, MarianMTModel, MarianTokenizer
from PIL import Image
from typing import Union, List, Tuple
from sentence_transformers import SentenceTransformer
import generar_descripciones

#Prueba

# Load the pre-trained Sentence-BERT model
model_encoder = SentenceTransformer('all-MiniLM-L12-v2')

# model = SentenceTransformer("jinaai/jina-embeddings-v2-base-es", trust_remote_code=True)
model_encoder.max_seq_length = 256


# Cargar modelo y procesador (misma configuración que en codificar_imagenes.py)
model_name = "openai/clip-vit-base-patch32"
model = CLIPModel.from_pretrained(model_name)
processor = CLIPProcessor.from_pretrained(model_name)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

# Cargar modelo Blip
blip_model_name = "Salesforce/blip-image-captioning-base"
blip_processor = BlipProcessor.from_pretrained(blip_model_name)
blip_model = BlipForConditionalGeneration.from_pretrained(blip_model_name).to(device)

# Cargar modelo para traducir
model_name_traduccion = "Helsinki-NLP/opus-mt-es-en"
tokenizer = MarianTokenizer.from_pretrained(model_name_traduccion)
traduccion_model = MarianMTModel.from_pretrained(model_name_traduccion)


def _compute_image_embedding(image: Union[str, Image.Image]) -> np.ndarray:
    if isinstance(image, str):
        img = Image.open(image).convert("RGB")
    elif isinstance(image, Image.Image):
        img = image.convert("RGB")
    else:
        raise TypeError("image debe ser una ruta (str) o PIL.Image.Image")

    inputs = processor(images=img, return_tensors="pt").to(device)
    with torch.no_grad():
        emb = model.get_image_features(**inputs)
    emb = emb.cpu().numpy().astype("float32")
    return emb

# Funcion para generar caption de una imagen y codificar
def generate_caption_embedding(image: Union[str, Image.Image]):
    if isinstance(image, str):
        img = Image.open(image).convert("RGB")
    elif isinstance(image, Image.Image):
        img = image.convert("RGB")
    else:
        raise TypeError("image debe ser una ruta (str) o PIL.Image.Image")
    
    # Generar caption
    inputs = blip_processor(images=img, return_tensors="pt").to(device)
    out = blip_model.generate(**inputs)
    caption = blip_processor.batch_decode(out, skip_special_tokens=True)[0]

    # Codificar caption
    embedding = model_encoder.encode([caption])
    return np.array(embedding)

# Función para traducir las descripciones
def traducir(descripcion):
            
    # Asegurarse de que des sea una lista para el tokenizer
    des_lista = [descripcion.strip()]
    
    try:
        inputs = tokenizer(des_lista, return_tensors="pt", padding=True, truncation=True)
        traducida = traduccion_model.generate(**inputs)
        tgt_text = tokenizer.batch_decode(traducida, skip_special_tokens=True)
        
        # Extraer solo el texto traducido y limpiar - CORRECCIÓN PRINCIPAL
        texto_final = tgt_text[0].strip() if tgt_text else "translation failed"		
    except Exception as e:
        print(f"Error traduciendo '{descripcion}': {e}")
    
    return texto_final


# Búsqueda por imagen
def search_by_image(query_image: Union[str, Image.Image], k = 5,index_path: str = "image_index.faiss",
                    metadata_path: str = "image_metadata.npz") -> List[Tuple[str, float]]:
    """Buscar los k vecinos más cercanos para `query_image`.

    - `query_image`: ruta a la imagen o `PIL.Image.Image`.
    - `index_path`: ruta al índice Faiss (archivo .faiss).
    - `metadata_path`: ruta al .npz que contiene `ids` y `embeddings` guardados.
    - `k`: número de resultados a devolver.

    Retorna una lista de tuplas `(id, distance)` ordenadas por distancia creciente.
    """
    # Cargar índice y metadatos
    index = faiss.read_index(index_path)
    data = np.load(metadata_path)
    ids = data["ids"]

    # Calcular embedding de la consulta
    q_emb = _compute_image_embedding(query_image)  # shape (1, D)

    # Buscar en Faiss
    distances, indices = index.search(q_emb, k)

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx == -1:
            continue
        # ids puede ser array de bytes/str; convertir a str
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])

        # Normalizar distancia a similitud en (0,1]: sim = 1 / (1 + dist)
        sim = 1.0 / (1.0 + float(dist))
        results.append((item_id, float(sim)))
            
    # Ordenar resultados
    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results

# Busqueda por caption
def search_by_caption(query_image: Union[str, Image.Image], k = 5,index_path: str = "scenexplain_index.faiss",
                    metadata_path: str = "image_metadata.npz") -> List[Tuple[str, float]]:

    """Buscar los k vecinos más cercanos para `query_caption`.

    - `query_caption`: texto de la consulta.
    - `index_path`: ruta al índice Faiss (archivo .faiss).
    - `metadata_path`: ruta al .npz que contiene `ids` y `embeddings` guardados.
    - `k`: número de resultados a devolver.

    Retorna una lista de tuplas `(id, distance)` ordenadas por distancia creciente.
    """
    # Cargar índice y metadatos
    index = faiss.read_index(index_path)
    data = np.load(metadata_path)
    ids = data["ids"]


    caption = generar_descripciones.generar_descripcion_imagen(query_image)
    print(f"Caption generado: {caption}")
    embedding = model_encoder.encode([caption])
    embedding = np.array(embedding)

    # Buscar en Faiss
    distances, indices = index.search(embedding, k)

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx == -1:
            continue
        # ids puede ser array de bytes/str; convertir a str
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])

        # Normalizar distancia a similitud en (0,1]: sim = 1 / (1 + dist)
        sim = 1.0 / (1.0 + float(dist))
        results.append((item_id, float(sim)))
            
    # Ordenar resultados
    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results

# Busqueda por descripcion
def search_by_description(query_image: Union[str, Image.Image], k = 5, index_path: str = "descripciones_index.faiss",
                    metadata_path: str = "image_metadata.npz") -> List[Tuple[str, float]]:

    """Buscar los k vecinos más cercanos para `query_caption`.

    - `query_caption`: texto de la consulta.
    - `index_path`: ruta al índice Faiss (archivo .faiss).
    - `metadata_path`: ruta al .npz que contiene `ids` y `embeddings` guardados.
    - `k`: número de resultados a devolver.

    Retorna una lista de tuplas `(id, distance)` ordenadas por distancia creciente.
    """
    # Cargar índice y metadatos
    index = faiss.read_index(index_path)
    data = np.load(metadata_path)
    ids = data["ids"]

    caption = generar_descripciones.generar_descripcion_imagen(query_image)
    embedding = model_encoder.encode([caption])
    embedding = np.array(embedding)

    # Buscar en Faiss
    distances, indices = index.search(embedding, k)

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx == -1:
            continue
        # ids puede ser array de bytes/str; convertir a str
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])

        # Normalizar distancia a similitud en (0,1]: sim = 1 / (1 + dist)
        sim = 1.0 / (1.0 + float(dist))
        results.append((item_id, float(sim)))
            
    # Ordenar resultados
    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results

# Comparando descripciones
def only_description(query, k = 5, descripction_index_path= "descripciones_index.faiss", metadata_path: str = "image_metadata.npz"):

    # Cargar índice y metadatos
    index = faiss.read_index(descripction_index_path)
    data = np.load(metadata_path)
    ids = data["ids"]

    embedding = model_encoder.encode([query])
    embedding = np.array(embedding)
    
    # Buscar en Faiss
    distances, indices = index.search(np.array(embedding), k)

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx == -1:
            continue
        # ids puede ser array de bytes/str; convertir a str
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])

        # Normalizar distancia a similitud en (0,1]: sim = 1 / (1 + dist)
        sim = 1.0 / (1.0 + float(dist))
        results.append((item_id, float(sim)))
            
    # Ordenar resultados
    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results


# Función de búsqueda híbrida
def hydrid_search(query_image: Union[str, Image.Image], k: int = 5, peso_imagen: float = 0.4, peso_caption: float = 0.2, peso_description= 0.2, umbral: float = 0.0, 
                  image_index_path: str = "image_index.faiss", caption_index_path: str = "scenexplain_index.faiss", descripction_index_path= "descripciones_index.faiss", metadata_path: str = "image_metadata.npz") -> List[Tuple[str, float]]:

    if not (peso_imagen >= 0 and peso_caption >= 0 and peso_description >= 0):
        raise ValueError("Los pesos deben ser no negativos")
    
    total = peso_imagen + peso_caption + peso_description

    if not (total == 1):
        raise ValueError("Los pesos deben sumar 1")


    # Cargar índices y metadatos
    image_index = faiss.read_index(image_index_path)
    caption_index = faiss.read_index(caption_index_path)
    descripction_index = faiss.read_index(descripction_index_path)
    data = np.load(metadata_path)
    ids = data["ids"]

    # Calcular embeddings de la consulta
    img_emb = _compute_image_embedding(query_image)  # shape (1, D)
    caption = generar_descripciones.generar_descripcion_imagen(query_image)
    embedding = model_encoder.encode([caption])
    cap_emb = np.array(embedding)

    # Buscar en ambos índices
    img_distances, img_indices = image_index.search(img_emb, k*2)
    cap_distances, cap_indices = caption_index.search(cap_emb, k*2)
    des_distances, des_indices = descripction_index.search(cap_emb, k*2)

    # Construir diccionarios de similitud para imagen, caption y descripcion
    sim_img = {}
    sim_cap = {}
    sim_des = {}
    for dist, idx in zip(img_distances[0], img_indices[0]):
        if idx == -1:
            continue
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])
        s = 1.0 / (1.0 + float(dist))
        sim_img[item_id] = max(sim_img.get(item_id, 0.0), s)

    for dist, idx in zip(cap_distances[0], cap_indices[0]):
        if idx == -1:
            continue
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])
        s = 1.0 / (1.0 + float(dist))
        sim_cap[item_id] = max(sim_cap.get(item_id, 0.0), s)
    for dist, idx in zip(des_distances[0], des_indices[0]):
        if idx == -1:
            continue
        try:
            item_id = str(ids[idx])
        except Exception:
            item_id = ids[idx].item() if hasattr(ids[idx], "item") else str(ids[idx])
        s = 1.0 / (1.0 + float(dist))
        sim_des[item_id] = max(sim_des.get(item_id, 0.0), s)

    # Unión de ids y cálculo del score total
    all_ids = set(list(sim_img.keys()) + list(sim_cap.keys()) + list(sim_des.keys()))
    combined = []
    for pid in all_ids:
        sim_i = float(sim_img.get(pid, 0.0))
        sim_c = float(sim_cap.get(pid, 0.0))
        sim_d = float(sim_des.get(pid, 0.0))
        score = sim_i * float(peso_imagen) + sim_c * float(peso_caption) + sim_d * float(peso_description)
        if score >= float(umbral):
            combined.append((pid, sim_i, sim_c, sim_d, score))

    # Ordenar y devolver top-k
    combined = sorted(combined, key=lambda x: x[4], reverse=True)

    return combined[:k]


def hybrid_search_description(
    query_image: Union[str, Image.Image],
    query: str,
    k: int = 5,
    peso_imagen: float = 0.4,
    peso_caption: float = 0.2,
    peso_description: float = 0.4,
    umbral: float = 0.0,
    metadata_path: str = "image_metadata.npz",
    tol: float = 1e-6
) -> List[Tuple[str, float, float, float, float]]:

    # Validación de pesos con tolerancia
    if not (peso_imagen >= 0 and peso_caption >= 0 and peso_description >= 0):
        raise ValueError("Los pesos deben ser no negativos")
    total = peso_imagen + peso_caption + peso_description
    if abs(total - 1.0) > tol:
        raise ValueError(f"Los pesos deben sumar 1 (suma actual = {total})")

    # Ejecutar búsquedas (estas funciones deben devolver [(pid, sim), ...], sim en (0,1])
    images = search_by_image(query_image, k * 2)     # [(pid, sim), ...]
    captions = search_by_caption(query_image, k * 2) # [(pid, sim), ...]
    descriptions = only_description(query, k * 2)    # [(pid, sim), ...]

    # Construir diccionarios (tomar la mejor similitud por pid)
    sim_img = {}
    for pid, sim in images:
        sim_img[pid] = max(sim_img.get(pid, 0.0), float(sim))

    sim_cap = {}
    for pid, sim in captions:
        sim_cap[pid] = max(sim_cap.get(pid, 0.0), float(sim))

    sim_des = {}
    for pid, sim in descriptions:
        sim_des[pid] = max(sim_des.get(pid, 0.0), float(sim))

    # Combinar scores ponderados
    all_ids = set(sim_img) | set(sim_cap) | set(sim_des)
    combined = []
    for pid in all_ids:
        s_i = float(sim_img.get(pid, 0.0))
        s_c = float(sim_cap.get(pid, 0.0))
        s_d = float(sim_des.get(pid, 0.0))
        score = s_i * peso_imagen + s_c * peso_caption + s_d * peso_description
        if score >= float(umbral):
            combined.append((pid, s_i, s_c, s_d, score))

    # Ordenar por score y retornar top-k
    combined.sort(key=lambda x: x[4], reverse=True)
    return combined[:k]

