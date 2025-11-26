import json
import sys
from typing import List, Dict, Any, Optional


def extract_products_from_getdata(data: Any) -> List[Dict[str, Any]]:
    """Extrae una lista plana de productos desde la estructura de get-data.json.

    Maneja dos formas comunes:
    - {'data': [ { 'products': [...] }, ... ]}
    - lista plana de productos
    """
    if isinstance(data, dict) and isinstance(data.get("data"), list):
        products = []
        for cat in data.get("data", []):
            ps = cat.get("products") or []
            if isinstance(ps, list):
                products.extend(ps)
        return products
    elif isinstance(data, list):
        return data
    elif isinstance(data, dict) and "SPANISH_TECH_PRODUCTS" in data:
        return data.get("SPANISH_TECH_PRODUCTS") or []
    else:
        # intentar interpretar el dict como producto único
        return [data]


def pick_first_image(product: Dict[str, Any]) -> str:
    imgs = product.get("images")
    if not imgs:
        return ""
    if isinstance(imgs, list):
        for img in imgs:
            if isinstance(img, dict):
                cand = img.get("origin") or img.get("url") or img.get("src")
                if cand:
                    return cand
            elif isinstance(img, str) and img.strip():
                return img.strip()
    elif isinstance(imgs, str) and imgs.strip():
        return imgs.strip()
    return ""


def filter_and_save(input_path: str = "tiodomin-products.json", output_path: str = "productos_filtrados.json") -> List[Dict[str, Any]]:
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    products = extract_products_from_getdata(data)

    out: List[Dict[str, Any]] = []
    for p in products:
        pid = p.get("id")
        name = p.get("name") or p.get("title")
        image = pick_first_image(p)

        out.append({
            "id": pid,
            "name": name,
            "images": image,
        })

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"Guardado {len(out)} productos en {output_path}")
    return out


if __name__ == "__main__":
    inp = sys.argv[1] if len(sys.argv) > 1 else "tiodomin-products.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "productos_filtrados.json"
    filter_and_save(inp, out)

"""# Leer y convertir en diccionario
with open("get-data.json", "r", encoding="utf-8") as file:
    datos = json.load(file)

productos = []

# Iterar sobre todas las categorías en "data"
for categoria in datos["data"]:
    # Verificar si la categoría tiene productos
    if "products" in categoria and categoria["products"]:
        for producto in categoria["products"]:
            producto_filtrado = {
                "id": producto["id"],
                "titulo": producto["name"],
                "descripcion": producto["description"],
                "imagenes": [img["origin"] for img in producto["images"]]
            }
            productos.append(producto_filtrado)

print(f"Total productos filtrados de todas las categorías: {len(productos)}")
print(productos[:2])  # Mostrar los primeros 2 productos como ejemplo"""