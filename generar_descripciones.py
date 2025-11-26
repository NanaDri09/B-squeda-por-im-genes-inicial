from pathlib import Path
import os
import json
import requests
import time
import logging
import base64
from typing import Any, Dict, List, Tuple, Optional
import productos_del_json 
from PIL import Image
import io

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# CONFIGURACIÓN DE TIMEOUT OPTIMIZADA
TIMEOUT_BASE = 60  # 60 segundos para imágenes normales
TIMEOUT_RETRY = 90  # 90 segundos para reintentos
MAX_RETRIES = 3  # Máximo de reintentos por imagen

api_key_1 = "po667G92UV67iwwbDd0I:855e83dc7fedc23f5cfa5812e545e041a8b2e56c852c8b68dde2f55a3336f0c9" #Pedro usada
api_key_2 = "tBQeh6it1cWS0toPuK4y:739b8ddedcce7b7c38b969ee8eeea49981e340097f73c77117cd0be41bb8f82c" #Andy  usada
api_key_3 = "3LlGDG45hvXWBk7ncfpk:b184d486d829d1ec2eacc8b221ddb1f0d57bf041d4314b82a11ebe66355370ce"  #Mia2 usada
api_key_4 = "W4PSjA5FRCCSzDaC8qGW:7c0bb63ab94823899c0072ce27a559d1e807d9d9503172ddf349fb1ebca493a1" #Andy2 usada

# sin usar
api_key_5 = "HLYprgpl4fMyACoj7VFa:ece7611e5f0c0d7f844a9f5dd6cecd5a1aed555637163f20658dad68fcc3dc9f" #yo3  usando en las descripciones solas
api_key_6 = "pZjMbhQ9VEVmb6R5jgm0:178f4fe0513b40c97ca636c3b507ae871237ae578da165b28aedbdd21ed161af" #pedro2 tempporal usada
api_key_7 = "71xRSZINITWDWvnngJOK:656d565848e3999f925cb28e980ea2f12de362d9dd56c2f32c435bdd1a668309" #pedro 3 temporal usada
api_key_8 = "SHLNXIl6MxFkz2wf1GOu:eb89f904e064a1d095d496417c61380f65aa44c32011fed8b2bc010e2f0e874a" #pedro 4 temporal usada
api_key_9 = "DQbd8Lv0wyicTzZpEpoA:1fd5299ee7ae1c3cc674f6767ff6b3a52cc22418b8f2f640a1b6ba9712ca4ce1" # pedro 5 temporal Usada
api_key_10 = "8qCx3KsKUbWuvASKnKO7:b72cb0b46df341d52191a9fdbe5c1ca256ad6f9b1a0bda0e76eabb8d8355eac2" # pedro temporal usada
api_key_11 = "mqUGngjh1JkLSEqYfYUz:ed4ddf0660c7cbe78ffd29f53fa475f6ac79a241d1e43f7c5e31ca804f6f6bc6" # pedro temporal usada
api_key_12 = "AVOxOSVJ3V1AHieTWKzn:f628c4ddb59318d19a8bb0769417ee8fbca21a878acbea506d94dc2a4cf19249" # pedro temporal usada
api_key_13 = "ydhdPGRhMwPBpF2DoFJH:d1752b1cc022592236dc43a22ad81c7c5c9785b8574f03527a631c110d6a9221" # pedro temporal usada
api_key_14 = "Ena8YelqANtqMa4YRLCq:89a56a22fd40bf8d6fbd746d62aa059cfcd5e51e48083bb91e263fc1f2deb2f6" #pedro temporal usada
api_key_15 = "3bF6piP0Ed1yM1XuBfCh:ecd28a9574cb41efb2c76fc025697b5d09229a26b707594bf84c66ba78dcc62c" #pedro temporal usada
api_key_16 = "fGp22h2gtCdWFRguJ7sq:7cd5e12611ee4dd8690d8c1e288cbf58743c8a7d192c4f740973c3fcc1a71c30" #pedro temporal
api_key_17 = "BNGTGGi3SvZMbOkKbLfA:131a54cfc8d2dc775badf491f8cfd11a8c8c559d4149c0a27ec09919292c6051" #pedro temporal
api_key_18 = "eN3c481Y4t56G1z2aj4r:11616ab34aa108fe19d7f73ca00710764e7ebd47e275ae6264ab6e001f63ab74" #pedro temporal
api_key_19 = "fxMmnTT1vM9k9s6tbWLd:2da496d94ade9db85dc3268286943167945f8df94b790aab7eb88d723040cec8" #pedro temporal

def image_to_base64(image_path: str) -> str:
    """Convierte imagen local a base64 con formato data URI."""
    try:
        
        with open(image_path, "rb") as f:
            image_bytes = f.read()
                
        # Determinar el tipo MIME basado en la extensión
        extension = Path(image_path).suffix.lower()
        mime_types = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg', 
            '.png': 'image/png',
            '.bmp': 'image/bmp',
            '.webp': 'image/webp'
        }
        mime_type = mime_types.get(extension, 'image/jpeg')
        
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')
        return f"data:{mime_type};base64,{image_b64}"
        
    except Exception as e:
        raise RuntimeError(f"Error procesando imagen {image_path}: {e}")

def call_scenex_api(image_path: str, api_key: str, algorithm: str = "jelly", language: str = "es", timeout: int = TIMEOUT_BASE, retry_count: int = 0) -> Any:
    """
    Llama al endpoint oficial de SceneX con imagen local convertida a base64.
    Incluye reintentos automáticos.
    """
    url = "https://api.scenex.jina.ai/v1/describe"

    # Convertir imagen local a base64
    image_data_uri = image_to_base64(image_path)

    # Payload optimizado para JELLY - descripciones concisas de productos
    payload = {
        "data": [
            {
                "image": image_data_uri,
                "algorithm": algorithm,
                "languages": [language],
                "features": {
                    "objects": True,
                    "colors": True,
                    "materials": True
                },
                "max_tokens": 120,
                "prompt": "Describe solo el producto, características principales y color. Sé conciso y directo."
            }
        ]
    }

    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }

    try:
        logger.debug(f"Enviando {Path(image_path).name} con algoritmo {algorithm} (intento {retry_count + 1})")
        response = requests.post(url, headers=headers, json=payload, timeout=timeout)
        
        if response.status_code == 200:

            return response.json()
        elif response.status_code == 400:
            error_text = response.text.lower()
            if "algorithm" in error_text and "not supported" in error_text:
                raise RuntimeError(f"Algoritmo '{algorithm}' no soportado.")
            else:
                raise RuntimeError(f"Error 400: {response.text}")
        elif response.status_code == 429:
            # Rate limiting - esperar y reintentar
            wait_time = 60  # Esperar 1 minuto
            logger.warning(f"Rate limit alcanzado. Esperando {wait_time} segundos...")
            time.sleep(wait_time)
            raise RuntimeError("Rate limit - reintentando...")
        else:
            error_detail = response.text
            try:
                error_json = response.json()
                error_detail = str(error_json)
            except:
                pass
            raise RuntimeError(f"SceneX API error {response.status_code}: {error_detail}")
            
    except requests.exceptions.Timeout:
        if retry_count < MAX_RETRIES:
            logger.warning(f"Timeout en intento {retry_count + 1}. Reintentando con timeout mayor...")
            # Reintentar con timeout más largo
            return call_scenex_api(image_path, api_key, algorithm, language, TIMEOUT_RETRY, retry_count + 1)
        else:
            raise RuntimeError(f"Timeout después de {MAX_RETRIES + 1} intentos")
    except requests.exceptions.ConnectionError:
        if retry_count < MAX_RETRIES:
            logger.warning(f"Error de conexión. Reintentando en 10 segundos...")
            time.sleep(10)
            return call_scenex_api(image_path, api_key, algorithm, language, timeout, retry_count + 1)
        else:
            raise RuntimeError("Error de conexión después de múltiples intentos")
    except Exception as e:
        raise RuntimeError(f"Error de conexión: {e}")

def extract_caption(resp: Any) -> str:
    """Extrae texto descriptivo de la respuesta de SceneX."""
    if resp is None:
        return ""
        
    if isinstance(resp, str):
        return resp.strip()
    
    if isinstance(resp, dict):
        if ('result' in resp and isinstance(resp['result'], list) and 
            len(resp['result']) > 0 and isinstance(resp['result'][0], dict)):
            
            first_result = resp['result'][0]
            
            if 'output' in first_result and first_result['output']:
                return first_result['output'].strip()
            
            if 'text' in first_result and first_result['text']:
                return first_result['text'].strip()
            
            if 'error' in first_result:
                error_msg = first_result['error'].get('message', 'Error desconocido')
                logger.warning(f"Error en API: {error_msg}")
                return ""
    
    return find_text_recursive(resp)


def find_text_recursive(obj) -> str:
    """Busca texto descriptivo recursivamente."""
    if isinstance(obj, str) and len(obj) > 20 and not obj.startswith('{'):
        return obj.strip()
    
    elif isinstance(obj, dict):
        for key, value in obj.items():
            if key in ['text', 'caption', 'description', 'output'] and isinstance(value, str) and value.strip():
                return value.strip()
            result = find_text_recursive(value)
            if result:
                return result
                
    elif isinstance(obj, list) and obj:
        return find_text_recursive(obj[0])
    
    return ""

def generar_descripciones_por_listas(
    lista_imagenes: List[str],
    lista_ids: List[int],
    api_key,
    algorithm: str = "jelly",
    language: str = "es",
    timeout: int = TIMEOUT_BASE,
    delay: float = 2.0  # Aumentar delay entre peticiones
) -> List[Tuple[int, str, str]]:

    """
    Genera descripciones CONCISAS para una lista de imágenes y sus IDs correspondientes.
    """
        
    if len(lista_imagenes) != len(lista_ids):
        raise ValueError(f"Las listas deben tener la misma longitud. Imágenes: {len(lista_imagenes)}, IDs: {len(lista_ids)}")
    
    resultados = []
    exitosas = 0
    fallos = 0
    descripciones_generadas = 0
    
    logger.info(f"Iniciando procesamiento de {len(lista_imagenes)} imágenes con algoritmo {algorithm.upper()}...")
    
    for i, (image_path, product_id) in enumerate(zip(lista_imagenes, lista_ids), start=1):
        if not Path(image_path).exists():
            logger.warning(f"[{i}/{len(lista_imagenes)}] Imagen no encontrada: {image_path}")
            resultados.append((product_id, image_path, ""))
            fallos += 1
            continue
        
        logger.info(f"[{i}/{len(lista_imagenes)}] Procesando {Path(image_path).name} (ID: {product_id}) con {algorithm.upper()}...")
        logger.info(f"Progreso global: {descripciones_generadas} descripciones generadas")
        
        try:
            response = call_scenex_api(image_path, api_key, algorithm, language, timeout)
            caption = extract_caption(response)
            
            if caption and "error" not in caption.lower():
                resultados.append((product_id, image_path, caption))
                exitosas += 1
                descripciones_generadas += 1
                logger.info(f"Descripción generada: {i})")
            else:
                resultados.append((product_id, image_path, ""))
                fallos += 1
                logger.warning(f"No se generó descripción válida")
                
        except Exception as e:
            resultados.append((product_id, image_path, ""))
            fallos += 1
            logger.error(f"Error: {e}")

        # Esperar entre peticiones (más tiempo para evitar rate limiting)
        if i < len(lista_imagenes):
            logger.info(f"Esperando {delay} segundos antes de la siguiente imagen...")
            time.sleep(delay)
        if i == 48:
            api_key = api_key_2
    
    logger.info(f"Procesamiento completado: {exitosas} exitosas, {fallos} fallos")
    logger.info(f"Total descripciones generadas en esta sesión: {descripciones_generadas}")
    
    return resultados

def guardar_resultados_json(
    resultados: List[Tuple[int, str, str]],
    output_file: str
) -> None:

    """Guarda los resultados en un archivo JSON."""

    datos_organizados = []
    
    for product_id, image_path, description in resultados:
        dato = {
            "id": product_id,
            "image_path": image_path,
            "filename": Path(image_path).name,
            "description": description,
            "description_length": len(description),
            "word_count": len(description.split()) if description else 0,
            "algorithm_used": "jelly",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        datos_organizados.append(dato)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(datos_organizados, f, ensure_ascii=False, indent=2)
    
    logger.info(f"Resultados guardados en: {output_file}")

def chunk_list(lst, n):
    """Divide una lista en sublistas de tamaño n"""
    for i in range(0, len(lst), n):
        yield lst[i:i + n]


def generar_descripciones_simple(imagenes: List[str], ids: List[int], algorithm: str = "jelly", output_file: str = "SceneXplain.json") -> List[str]:
    resultados_simples = []
    batch_size = 8
    api_keys = [api_key_6, api_key_7, api_key_14, api_key_15]  # Lista de cuentas para rotar
    
    for batch_index, (img_batch, id_batch) in enumerate(zip(chunk_list(imagenes, batch_size), chunk_list(ids, batch_size))):
        # Cambiar cuenta cada batch
        api_key = api_keys[batch_index % len(api_keys)]
        
        resultados_completos = generar_descripciones_por_listas(img_batch, id_batch, api_key, algorithm)
        resultados_simples.extend([desc for (_, _, desc) in resultados_completos])
    
    if output_file:
        guardar_resultados_json(list(zip(ids, imagenes, resultados_simples)), output_file)
    
    return resultados_simples

    
    
def generar_descripcion(image_path: str, algorithm: str = "jelly", language: str = "es", timeout: int = TIMEOUT_BASE) -> str:
    """
    Genera una descripción para una sola imagen y su ID correspondiente.
    """
        
    if not Path(image_path).exists():
        raise FileNotFoundError(f"Imagen no encontrada: {image_path}")
    
    logger.info(f"Procesando {Path(image_path).name}...")
    
    try:
        response = call_scenex_api(image_path, api_key_5, algorithm, language, timeout)
        caption = extract_caption(response)
        
        if caption and "error" not in caption.lower():
            logger.info(f"Descripción generada")
            return caption
        else:
            logger.warning(f"No se generó descripción válida")
            return ""
            
    except Exception as e:
        logger.error(f"Error procesando ID: {e}")
        return ""


# Funcion para genrar una descripcion a partir de una imagen: Image
def generar_descripcion_imagen(image: Image.Image, api_key: Optional[str] = None, algorithm: str = "jelly", language: str = "es", timeout: int = TIMEOUT_BASE) -> str:
    """Genera la descripción completa para un objeto PIL Image.

    Parámetros:
      - image: instancia de PIL.Image.Image (no ruta)
      - api_key: clave de SceneX (si None, usa api_key_5 por defecto)
      - algorithm, language, timeout: passthrough para la petición

    Retorna la descripción completa (sin truncar). Devuelve cadena vacía en caso de error.
    """
    if api_key is None:
        api_key = api_key_16

    # Convertir PIL Image a data URI (base64)
    try:
        buf = io.BytesIO()
        # Guardar como PNG para preservar transparencia si existe
        image.save(buf, format="PNG")
        image_bytes = buf.getvalue()
        mime_type = "image/png"
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')
        data_uri = f"data:{mime_type};base64,{image_b64}"
    except Exception as e:
        logger.error(f"Error convirtiendo PIL Image a bytes: {e}")
        return ""

    # Construir payload similar a call_scenex_api
    payload = {
        "data": [
            {
                "image": data_uri,
                "algorithm": algorithm,
                "languages": [language],
                "features": {"objects": True, "colors": True, "materials": True},
            }
        ]
    }

    headers = {"x-api-key": api_key, "Content-Type": "application/json"}
    url = "https://api.scenex.jina.ai/v1/describe"

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
    except requests.exceptions.RequestException as e:
        logger.error(f"Error de conexión enviando imagen en memoria: {e}")
        return ""

    if resp.status_code != 200:
        body = resp.text
        try:
            body = resp.json()
        except Exception:
            pass
        logger.error(f"SceneX API error {resp.status_code}: {body}")
        return ""

    try:
        resp_json = resp.json()
    except Exception:
        resp_json = resp.text

    caption = extract_caption(resp_json)
    return caption or ""


def generar_descripciones_from_images_and_ids(images: List[Image.Image], ids: List[int], api_key: Optional[str] = None, algorithm: str = "jelly", language: str = "es", timeout: int = TIMEOUT_BASE, delay: float = 1.0) -> List[Tuple[int, str]]:
    """Genera descripciones para una lista de objetos PIL Image y devuelve lista de tuplas (id, caption).

    No trunca las descripciones. Si hay error con una imagen devuelve cadena vacía en su lugar.
    """
    if len(images) != len(ids):
        raise ValueError("Las listas de imágenes e ids deben tener la misma longitud")
    if api_key is None:
        api_key = api_key_5

    resultados: List[Tuple[int, str]] = []
    for img, pid in zip(images, ids):
        cap = generar_descripcion_imagen(img, api_key=api_key, algorithm=algorithm, language=language, timeout=timeout)
        resultados.append((pid, cap))
        time.sleep(delay)

    return resultados

