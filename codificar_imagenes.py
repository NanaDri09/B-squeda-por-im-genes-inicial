import productos_del_json 
import torch
import numpy as np
import faiss
from transformers import CLIPModel, CLIPProcessor, BlipProcessor, BlipForConditionalGeneration,  MarianMTModel, MarianTokenizer
from PIL import Image
from tqdm import tqdm
from pathlib import Path
import requests
import generar_descripciones
from sentence_transformers import SentenceTransformer


# Load the pre-trained Sentence-BERT model
model_encoder = SentenceTransformer('all-MiniLM-L12-v2')

# model = SentenceTransformer("jinaai/jina-embeddings-v2-base-es", trust_remote_code=True)
model_encoder.max_seq_length = 256


# Cargar modelo y procesador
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

image_urls = [producto["images"] for producto in productos_del_json.PRODUCTS_JSON]
image_ids = [producto["id"] for producto in productos_del_json.PRODUCTS_JSON]
products_des = [producto["short_description"] for producto in productos_del_json.PRODUCTS_JSON]



# Función para obtener embeddings de imágenes
def get_image_embeddings(image_paths):
    embeddings = []
    for image_path in tqdm(image_paths, desc="Procesando imágenes"): # Barra de progreso
        image = Image.open(image_path).convert("RGB")
        inputs = processor(images=image, return_tensors="pt").to(device) # Procesar la imagen
        with torch.no_grad():
            image_embedding = model.get_image_features(**inputs) # Obtener el embedding de la imagen
        image_embedding = image_embedding.cpu().numpy() # Mover a CPU y convertir a numpy
        embeddings.append(image_embedding) 
    return np.vstack(embeddings) # Apilar todos los embeddings en una matriz

# Función para crear captions
def generate_caption(image_paths):
    captions = []
    for image_path in tqdm(image_paths, desc="Generando captions"): # Barra de progreso
        image = Image.open(image_path).convert("RGB")
        inputs = blip_processor(images=image, return_tensors="pt").to(device)
        out = blip_model.generate(**inputs)
        caption = blip_processor.batch_decode(out, skip_special_tokens=True)[0]
        captions.append(caption)
    return captions


# Función para obtener embeddings con sentence transformer
def text_to_clip_embedding(captions):
    embeddings = []
    for caption in captions:
        inputs = processor(text=[caption], return_tensors="pt", padding=True).to(device)
        with torch.no_grad():
            emb = model.get_text_features(**inputs)
            image_embedding = emb.cpu().numpy() # Mover a CPU y convertir a numpy
        embeddings.append(image_embedding) 
    return np.vstack(embeddings) # Apilar todos los embeddings en una matriz

# Función para traducir las descripciones
def traducir(descripciones):
    traducidas = []
    for des in descripciones:
        # Verificar que des sea un string válido
        if not isinstance(des, str) or not des.strip():
            traducidas.append("empty description")
            continue
            
        # Asegurarse de que des sea una lista para el tokenizer
        des_lista = [des.strip()]
        
        try:
            inputs = tokenizer(des_lista, return_tensors="pt", padding=True, truncation=True)
            traducida = traduccion_model.generate(**inputs)
            tgt_text = tokenizer.batch_decode(traducida, skip_special_tokens=True)
            
            # Extraer solo el texto traducido y limpiar - CORRECCIÓN PRINCIPAL
            texto_final = tgt_text[0].strip() if tgt_text else "translation failed"
            traducidas.append(texto_final)  # Agregar STRING, no lista
            
        except Exception as e:
            print(f"Error traduciendo '{des}': {e}")
            traducidas.append("translation error")
    
    return traducidas
    

# Crear indice  
def created_index(embeddings):
    dimension = embeddings.shape[1]  # Dimensión de los embeddings
    index = faiss.IndexFlatL2(dimension)  # Crear un índice plano con distancia L2
    index.add(embeddings)  # Agregar los embeddings al índice
    return index


# Guardar el indice
def save_index(index, file_path):
    faiss.write_index(index, file_path)

# Guardar metadata (id, embeddings)
def save_metadata(ids, embeddings, captions, descripciones, file_path):
    np.savez_compressed(file_path, ids=ids, embeddings=embeddings, captions=captions, descripciones=descripciones)


# Cargar el indice
def load_index(file_path):
    return faiss.read_index(file_path)

# Cargar metadata
def load_metadata(file_path):
    data = np.load(file_path)
    return data["ids"], data["embeddings"], data["captions"], data["descripciones"]


# Función para imprimir captions y comprobar
def captions(captions):
    a = 1
    for i in captions:
        print(f"{a}: {i}")
        a += 1
    
# Compilar todo
if __name__ == "__main__":
    

    #Obtener el embedding de las imagenes
    embeddings = get_image_embeddings(image_urls)
    print("Embeddings de imágenes calculados.")

    traducidas = traducir(products_des)
    print("Descripciones traducidas.")

    embeddings_descripciones = model_encoder.encode(traducidas)
    print("Embeddings de descripciones calculados y traducidas.")

    captions_scenexplain = generar_descripciones.generar_descripciones_simple(image_urls, image_ids)
    captions_scenexplain_embedding = model_encoder.encode(captions_scenexplain)
    print("indice de caption con scenexplain generados")


    index_images = created_index(embeddings)
    index_captions = created_index(np.array(captions_scenexplain_embedding  ))
    index_descripciones = created_index(np.array(embeddings_descripciones))
    print("Índices creados.")

    save_index(index_images, "image_index.faiss")
    save_index(index_captions, "scenexplain_index.faiss")
    save_index(index_descripciones, "descripciones_index.faiss")

    save_metadata(image_ids, embeddings, captions_scenexplain_embedding, embeddings_descripciones, "image_metadata.npz")
    print("Índice y metadatos guardados.")
            
    """
    captions_generadas = generate_caption(image_urls)
    print("Captions generados.")

    embeddings_captions = model_encoder.encode(captions_generadas)
    print("Embeddings de captions calculados.")
    """
