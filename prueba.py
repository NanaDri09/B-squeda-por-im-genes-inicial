import streamlit as st
from PIL import Image
import io
import busqueda
import productos_del_json

# Configuración de la página
st.set_page_config(page_title="Búsqueda por imagen", layout="centered")

# Estilos CSS
st.markdown(
    """
    <style>
    body, .stApp {
        background-color: #7B3FAD; /* Fondo púrpura */
        color: #FFFFFF; /* Texto blanco */
    }
    .titulo {
        color: #FFFFFF;
        font-weight: 700;
        font-size: 28px;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtitulo {
        color: #FFFFFF;
        font-size: 18px;
        text-align: center;
        margin-bottom: 20px;
    }
    .result-title {
        color: #000000; 
        font-weight: 600;
        font-size: 16px;
        margin-bottom: 5px;
    }
    /* Botones morados con letras blancas */
    div.stButton > button {
        background-color: #6A0DAD; /* Morado oscuro */
        color: white;
        border-radius: 8px;
        padding: 0.5em 1em;
        font-weight: bold;
    }
    div.stButton > button:hover {
        background-color: #4B0082; /* Más oscuro al pasar el mouse */
        color: white;
    }
    /* Caja de subida de archivo con un tono más claro */
    section[data-testid="stFileUploader"] {
        background-color: #D8BFD8; 
        padding: 15px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Encabezados
st.markdown("<div class='titulo'>Búsqueda por imagen</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitulo'>Sube una imagen y encuentra productos similares</div>", unsafe_allow_html=True)

# Selección del tipo de búsqueda
tipo_busqueda = st.radio(
    "Selecciona el tipo de búsqueda:",
    ["Búsqueda por imagen", "Búsqueda híbrida extra"],
    horizontal=True
)

# Parámetros comunes
k = st.slider("Resultados (k)", min_value=1, max_value=10, value=5)
umbral = st.slider("Umbral de similitud (0-1)", min_value=0.0, max_value=1.0, value=0.0, step=0.01)

def mostrar_resultados(results):
    if not results:
        st.info("No se encontraron resultados que superen el umbral.")
        return
    for rank, (item_id, score) in enumerate(results, start=1):
        prod = None
        try:
            prod = productos_del_json.get_product_with_image(int(item_id))
        except Exception:
            prod = None

        col1, col2 = st.columns([1, 2])
        with col1:
            if prod and prod.get("images") is not None:
                st.image(prod["images"], width=150)
            else:
                st.write("(sin imagen)")
        with col2:
            title = prod.get("name") if prod else item_id
            st.markdown(f"<div class='result-title'>{rank}. {title}</div>", unsafe_allow_html=True)
            st.write(f"ID: {item_id}")
            st.write(f"Score: {score:.4f}")

def mostrar_resultados_hibridos(results):
    if not results:
        st.info("No se encontraron resultados que superen el umbral.")
        return
    for rank, (item_id, sin_i, sin_c, sin_d, score) in enumerate(results, start=1):
        prod = None
        try:
            prod = productos_del_json.get_product_with_image(int(item_id))
        except Exception:
            prod = None

        col1, col2 = st.columns([1, 2])
        with col1:
            if prod and prod.get("images") is not None:
                st.image(prod["images"], width=150)
            else:
                st.write("(sin imagen)")
        with col2:
            title = prod.get("name") if prod else item_id
            st.markdown(f"<div class='result-title'>{rank}. {title}</div>", unsafe_allow_html=True)
            st.write(f"ID: {item_id}")
            st.write(f"Score: {score:.4f}")
            st.write(f"Similitud Imagen: {sin_i:.4f}")
            st.write(f"Similitud Caption: {sin_c:.4f}")
            st.write(f"Similitud Descripción: {sin_d:.4f}")

# BÚSQUEDA POR IMAGEN
if tipo_busqueda == "Búsqueda por imagen":
    # Subida de imagen
    uploaded = st.file_uploader("Sube una imagen (PNG/JPG)", type=["png", "jpg", "jpeg"], accept_multiple_files=False)
    
    if uploaded is not None:
        image_bytes = uploaded.read()
        try:
            query_img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        except Exception as e:
            st.error(f"No se pudo leer la imagen: {e}")
            query_img = None

        if query_img is not None:
            st.image(query_img, caption="Imagen de consulta", use_container_width=True)

            # Sliders para pesos (búsqueda híbrida)
            peso_imagen = st.slider("Peso imagen", min_value=0.0, max_value=1.0, value=0.6, step=0.05)
            peso_caption = st.slider("Peso caption", min_value=0.0, max_value=1.0, value=0.2, step=0.05)
            peso_description = st.slider("Peso descripción", min_value=0.0, max_value=1.0, value=0.2, step=0.05)

            # Botones: caption-only, imagen-only, híbrida
            col_btn1, col_btn2, col_btn3, col_btn4 = st.columns(4)
            with col_btn1:
                buscar_caption = st.button("Buscar por caption")
            with col_btn2:
                buscar_imagen = st.button("Buscar por imagen")
            with col_btn3:
                buscar_descripcion = st.button("Buscar por descripción")
            with col_btn4:
                buscar_hibrida = st.button("Buscar híbrida")

            # Ejecutar búsquedas según botón
            if buscar_imagen:
                with st.spinner("Calculando embedding y buscando por imagen..."):
                    try:
                        # Llamada corregida según la firma real
                        results = busqueda.search_by_image(query_img, k)
                    except Exception as e:
                        st.error(f"Error al ejecutar la búsqueda por imagen: {e}")
                        results = []
                mostrar_resultados(results)

            if buscar_caption:
                with st.spinner("Generando caption y buscando por caption..."):
                    try:
                        # Llamada corregida según la firma real
                        results = busqueda.search_by_caption(query_img, k)
                    except Exception as e:
                        st.error(f"Error al ejecutar la búsqueda por caption: {e}")
                        results = []
                mostrar_resultados(results)

            if buscar_hibrida:
                with st.spinner("Realizando búsqueda híbrida..."):
                    try:
                        # Llamada corregida según la firma real
                        results = busqueda.hydrid_search(
                            query_img, 
                            k=k, 
                            peso_imagen=peso_imagen, 
                            peso_caption=peso_caption, 
                            peso_description=peso_description, 
                            umbral=umbral
                        )
                    except Exception as e:
                        st.error(f"Error al ejecutar la búsqueda híbrida: {e}")
                        results = []
                mostrar_resultados_hibridos(results)
                
            if buscar_descripcion:
                with st.spinner("Buscando por descripción..."):
                    try:
                        results = busqueda.search_by_description(query_img, k)
                    except Exception as e:
                        st.error(f"Error al ejecutar la búsqueda por descripción: {e}")
                        results = []
                mostrar_resultados(results)
    else:
        st.info("Sube una imagen para iniciar la búsqueda")

# BÚSQUEDA HÍBRIDA EXTRA
else:  # Búsqueda híbrida extra
    st.subheader("Búsqueda Híbrida Extra")
    
    descripcion_query = st.text_area(
        "Descripción del producto:",
        placeholder="Ej: Vestido rojo de fiesta con escote en V",
        height=100
    )
    
    # Subida de imagen 
    uploaded = st.file_uploader("Sube una imagen", type=["png", "jpg", "jpeg"], accept_multiple_files=False)
    
    if uploaded is not None:
        image_bytes = uploaded.read()
        try:
            query_img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            st.image(query_img, caption="Imagen de consulta", use_container_width=True)
        except Exception as e:
            st.error(f"No se pudo leer la imagen: {e}")
            query_img = None
    else:
        query_img = None
        st.info("Puedes subir una imagen opcionalmente")

    # Sliders para pesos en búsqueda híbrida extra
    st.subheader("Configuración de pesos")
    peso_imagen = st.slider("Peso imagen", min_value=0.0, max_value=1.0, value=0.4, step=0.05, key="peso_img_extra")
    peso_caption = st.slider("Peso caption", min_value=0.0, max_value=1.0, value=0.3, step=0.05, key="peso_cap_extra")
    peso_description = st.slider("Peso descripción", min_value=0.0, max_value=1.0, value=0.3, step=0.05, key="peso_desc_extra")

    # Botón de búsqueda para híbrida extra
    if st.button("Buscar", key="buscar_hibrida_extra"):
        if not descripcion_query and query_img is None:
            st.error("Por favor, proporciona al menos una descripción o una imagen")
        else:
            with st.spinner("Realizando búsqueda híbrida extra..."):
                try:
                    # Usar hydrid_search_description que combina imagen y descripción
                    results = busqueda.hybrid_search_description(
                        query_image=query_img,
                        query=descripcion_query,
                        k=k,
                        peso_imagen=peso_imagen,
                        peso_caption=peso_caption,
                        peso_description=peso_description,
                        umbral=umbral
                    )
                    mostrar_resultados_hibridos(results)
                except Exception as e:
                    st.error(f"Error al ejecutar la búsqueda híbrida extra: {e}")
                    results = []