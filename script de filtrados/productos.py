from PIL import Image


PRODUCTS = [
    # Laptops y Computadoras
    {
        "id": "laptop-001",
        "title": "MacBook Pro 16 pulgadas M3 Max",
        "caption": " ",
        "url": "Imagenes/MacBook Pro 16 pulgadas M3 Max.jpg",
    },
    {
        "id": "laptop-002", 
        "title": "Dell XPS 13 Plus Ultrabook",
        "caption": " ",
        "url": "Imagenes/Dell XPS 13 Plus Ultrabook.jpg",
    },
    {
        "id": "laptop-003",
        "title": "ASUS ROG Strix G17 Laptop Gaming",
        "caption": " ",
        "url": "Imagenes/ASUS ROG Strix G17 Laptop Gaming.jpg",
    },
    {
        "id": "laptop-004",
        "title": "Lenovo ThinkPad X1 Carbon Gen 11",
        "caption": " ",
        "url": "Imagenes/Lenovo ThinkPad X1 Carbon Gen 11.jpg",
    },
    {
        "id": "laptop-005",
        "title": "Hp Spectre x360 Convertible",
        "caption": " ",
        "url": "Imagenes/HP Spectre x360 Convertible.jpg",
    },
    
    # Smartphones
    {
        "id": "phone-001",
        "title": "iPhone 15 Pro Max",
        "caption": " ",
        "url": "Imagenes/iPhone 15 Pro Max.png",
    },
    {
        "id": "phone-002",
        "title": "Samsung Galaxy S24 Ultra",
        "caption": " ",
        "url": "Imagenes/Samsung Galaxy S24 Ultra.jpg",
    },
    {
        "id": "phone-003",
        "title": "Samsung Galaxy S24 Ultra 2",
        "caption": " ",
        "url": "Imagenes/Samsung Galaxy S24 Ultra 2.jpg",
    },
    {
        "id": "phone-004",
        "title": "Xiaomi 14 Ultra",
        "caption": " ",
        "url": "Imagenes/Xiaomi 14 Ultra.jpg"
    },
    {
        "id": "phone-005",
        "title":"OnePlus 12",
        "caption": " ",
        "url": "Imagenes/OnePlus 12.jpg",
    }
]


def get_product_with_image(product_id):
    """Devuelve un diccionario con la información del producto y la imagen cargada.

    - Busca el producto en `PRODUCTS` por su `id`.
    - Normaliza el campo de título: si el producto usa `tittle` lo mapea a `title`.
    - Carga la imagen desde la ruta indicada en `url` y la devuelve bajo la clave `image`.

    Retorna `None` si no existe el producto.
    """
    for producto in PRODUCTS:
        if producto.get("id") == product_id:
            # Copiar para no mutar la estructura original
            result = producto.copy()
            # Normalizar título
            if "title" not in result and "tittle" in result:
                result["title"] = result.get("tittle")

            img_path = result.get("url")
            img = None
            if img_path:
                try:
                    img = Image.open(img_path).convert("RGB")
                except Exception:
                    img = None

            result["image"] = img
            return result

    return None


