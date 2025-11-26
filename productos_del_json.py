from PIL import Image
import Imagenes

PRODUCTS_JSON =[
  {
    "id": 63,
    "name": "APlus Batería 12V/7A",
    "short_description": "APlus Batería 12V/7A",
    "images": "Imagenes/1.png"
  },
  {
    "id": 66,
    "name": "APlus UPS Backup 600VA para PC escritorio",
    "short_description": "UPS Backup de 600VA, marca Aplus para PC escritorio.",
    "images": "Imagenes/2.png"
  },
  {
    "id": 94,
    "name": "APlus PlusGuard 4-30A Protector de Voltaje Alambrado 30A 110V",
    "short_description": "APlus PlusGuard 4-30A Protector de Voltaje Alambrado 30A 110V",
    "images": "Imagenes/3.png"
  },
  {
    "id": 101,
    "name": "MAXELL BATERÍA ALCALINA AAA 2PK BLISTER LR03",
    "short_description": "BATERÍA ALCALINA AAA 2PK BLISTER LR03",
    "images": "Imagenes/4.png"
  },
  {
    "id": 104,
    "name": "Batería alcalina tipo C  Maxell 2pk LR14",
    "short_description": "BATERÍA ALCALINA TIPO C 2PK LR14",
    "images": "Imagenes/5.png"
  },
  {
    "id": 220,
    "name": "Maxell 6LF22-6LR61 1PK Batería Alcalina",
    "short_description": "Batería alcalina de alto rendimiento",
    "images": "Imagenes/6.png"
  },
  {
    "id": 223,
    "name": "Maxell LR20 2PK Batería Alcalina",
    "short_description": "Batería alcalina de tamaño LR20, paquete de 2 unidades",
    "images": "Imagenes/7.png"
  },
  {
    "id": 262,
    "name": "Bateria alcalina AAA Maxell 5PK 1,5v",
    "short_description": "Batería alcalina de tamaño AAA, paquete de 5 unidades, 1,5 V",
    "images": "Imagenes/8.png"
  },
  {
    "id": 265,
    "name": "Bateria Alcalina AA Maxell 2PK LR6",
    "short_description": "Bateria alcalina duradera de tamaño LR6",
    "images": "Imagenes/9.png"
  },
  {
    "id": 274,
    "name": "Batería AGM, Upower,12V 7A MU-UPS 7 2-12S F1 segurity (2)",
    "short_description": "Bateria upowe AGM de 12 V, 7 Ah, modelo MU-UPS 7 con configuración 2-12S.",
    "images": "Imagenes/10.png"
  },
  {
    "id": 308,
    "name": "Sistema Solar Hibrido 5KW",
    "short_description": "Kit  solar kW: 5 paneles bifaciales de 610 W, Inversor hibrido 5kW y tensión 110v/220v.",
    "images": "Imagenes/11.png"
  },
  {
    "id": 84,
    "name": "Taurus Turbo 1000 Ventilador",
    "short_description": "Ventilador 16\" 30% más aire 127V 45W",
    "images": "Imagenes/12.png"
  },
  {
    "id": 166,
    "name": "Taurus Austros Ventilador de Pedestal 16''",
    "short_description": "Ventilador 16\" tres velocidades, menos ruido",
    "images": "Imagenes/13.png"
  },
  {
    "id": 233,
    "name": "Ventilador de Techo Negro y dorado Royal 56¨",
    "short_description": "Ventilador de Techo Negro y dorado, marca Royal de 56¨",
    "images": "Imagenes/14.png"
  },
  {
    "id": 268,
    "name": "Taurus Silent Power Ventilador",
    "short_description": "Ventilador de 18\"Pedestal y soporte de pared, potencia 75W TECNOLOGÍA ECOJET.",
    "images": "Imagenes/15.png"
  },
  {
    "id": 167,
    "name": "Taurus Stardust Ventilador",
    "short_description": "Ventilador compacto con diseño elegante y flujo de aire eficiente",
    "images": "Imagenes/16.png"
  },
  {
    "id": 277,
    "name": "Aire Acondicionado Selectron tipo Split 12000 BTU",
    "short_description": "Aire Acondicionado Selectron tipo Split 12000 BTU",
    "images": "Imagenes/17.png"
  },
  {
    "id": 291,
    "name": "PROTECTOR VOLTAJE 30A I-527 MOLD (220 V) Aplus",
    "short_description": "PROTECTOR VOLTAJE 30A (220 V)",
    "images": "Imagenes/18.png"
  },
  {
    "id": 11,
    "name": "PREMIER LAVADORA SEMI-AUTOMATICA 6KG.",
    "short_description": "LAVADORA SEMI-AUTOMATICA 6KG. Doble tina, centrifugado 4Kg,",
    "images": "Imagenes/19.png"
  },
  {
    "id": 13,
    "name": "PREMIER SOPORTE DE PARED PARA TV (32\" - 80\").",
    "short_description": "SOPORTE DE PARED PREMIER funcional para televisores (32\" - 80\").",
    "images": "Imagenes/20.png"
  },
  {
    "id": 32,
    "name": "SELECTRON TV 50\" 4K SMART ISDBT BLUETOOTH, ANDROID 11.",
    "short_description": "Televisor de 50\",  resolución 4K  SMART.Androide 11",
    "images": "Imagenes/21.png"
  },
  {
    "id": 33,
    "name": "TV SELECTRON  65\" 4K SMART ISDBT BLUETOOTH, ANDROID 11.",
    "short_description": "SELECTRON TV 65\" 4K SMART ISDBT BLUETOOTH, ANDROID 11.",
    "images": "Imagenes/22.png"
  },
  {
    "id": 34,
    "name": "SELECTRON TV 43\" FHD SMART ISDBT BLUETOOTH, ANDROID 11.",
    "short_description": "SELECTRON TV 43\" FHD SMART ISDBT BLUETOOTH, ANDROID 11.",
    "images": "Imagenes/23.png"
  },
  {
    "id": 111,
    "name": "Taurus Hair Pro Cortador De Pelo",
    "short_description": "Taurus Hair Pro Cortador De Pelo",
    "images": "Imagenes/24.png"
  },
  {
    "id": 123,
    "name": "Taurus Lanche Max 2 Sandwichera 2 Panes",
    "short_description": "Sandwichera de 2 Panes marca Taurus Lanche Max 2. Practica y compacta",
    "images": "Imagenes/25.png"
  },
  {
    "id": 126,
    "name": "Taurus Leonis Tostador Inoxidable de Pan",
    "short_description": "Taurus Leonis Tostador Inoxidable de Pan",
    "images": "Imagenes/26.png"
  },
  {
    "id": 129,
    "name": "Taurus Remoline Batidora de Inmersión",
    "short_description": "Taurus Remoline Batidora de Inmersión",
    "images": "Imagenes/27.png"
  },
  {
    "id": 139,
    "name": "Selectron TV 32\" Smart TV",
    "short_description": "TELEVISOR SELECTRON SLE-32E00 SMART TV 32″ HD ANDROID 13.",
    "images": "Imagenes/28.png"
  },
  {
    "id": 141,
    "name": "Royal Olla Reina",
    "short_description": "Royal Olla de presión eléctrica 6L Reina",
    "images": "Imagenes/29.png"
  },
  {
    "id": 147,
    "name": "Premier Cafetera Eléctrica",
    "short_description": "Premier Cafetera para Expreso Eléctrica 6 Tazas. Modelo: CM-8499",
    "images": "Imagenes/30.png"
  },
  {
    "id": 149,
    "name": "TAURUS EVAN LICUADORA",
    "short_description": "Licuadora compacta y potente, ideal para preparar batidos y purés diarios.",
    "images": "Imagenes/31.png"
  },
  {
    "id": 158,
    "name": "Taurus Citrix Exprimidor de Jugos con Jarra De Vidrio",
    "short_description": "Exprimidor de cítricos y jugos con jarra de vidrio.",
    "images": "Imagenes/32.png"
  },
  {
    "id": 178,
    "name": "REGLETA CON PROTECTOR DE VOLTAJE Y USB",
    "short_description": "Regleta de enchufes con protector de sobretensión y puerto(s) USB integrados.",
    "images": "Imagenes/33.png"
  },
  {
    "id": 253,
    "name": "LAVADORA SEMI AUTOMATICA, MILEXUS, ML-WM-7KGS",
    "short_description": "Lavadora semiautomática Milexus ML-WM-7KGS, capacidad de 7 kg",
    "images": "Imagenes/34.png"
  },
  {
    "id": 271,
    "name": "Taurus Juliette Secadora de Cabello",
    "short_description": "Secadora de Cabello Marca Taurus modelo Juliette.",
    "images": "Imagenes/35.png"
  },
  {
    "id": 280,
    "name": "Hidro Lavadora COOFIX 1400PSI",
    "short_description": "idrolavadora COOFIX de alta presión 1400 PSI, ideal para limpieza de terrazas.",
    "images": "Imagenes/36.png"
  },
  {
    "id": 283,
    "name": "Premier Bomba de Agua 1HP",
    "short_description": "Bomba de Agua de 1HP Marca Premier, altura máxima de impulso 48m",
    "images": "Imagenes/37.png"
  },
  {
    "id": 284,
    "name": "CR-Turbo Bomba de Agua 1/2 HP, 110V/60Hz",
    "short_description": "Bomba de agua CR-Turbo de 1/2 HP, compatible con 110V/60Hz",
    "images": "Imagenes/38.png"
  },
  {
    "id": 287,
    "name": "ROYAL RFH35 NEVERA HORIZONTAL 3,5 PIES - 100L",
    "short_description": "NEVERA HORIZONTAL 3,5 PIES - 100L, marca ROYAL, modelo RFH35.",
    "images": "Imagenes/39.png"
  },
  {
    "id": 289,
    "name": "ROYAL RWA090 LAVADORA AUTOMATICA 9KG",
    "short_description": "-Lavadora automática de 9 kilos, ahorra agua y energía.",
    "images": "Imagenes/40.png"
  },
  {
    "id": 293,
    "name": "REGLETA CON PROTECCION DE SOBRECARGA 10A, 4 SALIDAS, CABLE DE 1 M",
    "short_description": "APlus PlusExtend 1-10A-10M Regleta con Protección de Sobrecarga.",
    "images": "Imagenes/41.png"
  },
  {
    "id": 303,
    "name": "Caja decodificadora HH JD-TVB-202201",
    "short_description": "Caja descodificadora alta definición, 90-264V/60hz, control remoto, cable HDMI",
    "images": "Imagenes/42.png"
  },
  {
    "id": 24,
    "name": "APC Back-UPS BVN650M1 BATTERY BACKUP & SURGE PROTECTOR.",
    "short_description": "APC Back-UPS BVN650M1 BATTERY BACKUP & SURGE PROTECTOR.",
    "images": "Imagenes/43.png"
  },
  {
    "id": 22,
    "name": "PROCESADOR INTEL COREI3-10105 (CACHÉ DE 6M, HASTA 4.4 GHz).",
    "short_description": "PROCESADOR INTEL COREI3-10105 (CACHÉ DE 6M, HASTA 4.4 GHz).",
    "images": "Imagenes/44.png"
  },
  {
    "id": 23,
    "name": "COMBO TECLADO RATON LOGITECH MK120 USB NEGRO",
    "short_description": "Logitech MK120 Combo con Teclado y Ratón con Cable para Windows.",
    "images": "Imagenes/45.png"
  },
  {
    "id": 25,
    "name": "ADATA MEMORIA USB C008 64GB USB 2.0 BLANCO - AZUL.",
    "short_description": "ADATA LAPIZ USB C008 64GB USB 2.0 BLANCO - AZUL.",
    "images": "Imagenes/46.png"
  },
  {
    "id": 31,
    "name": "GEMBIRD CONECTOR RJ45 CAT.6 FTP (100 UDS).",
    "short_description": "GEMBIRD CONECTOR RJ45 CAT.6 FTP (100 UDS).",
    "images": "Imagenes/47.png"
  },
  {
    "id": 88,
    "name": "Maxell CA-MOWR-MXG Gaming M",
    "short_description": "Maxell CA-MOWR-MXG Gaming M",
    "images": "Imagenes/48.png"
  },
  {
    "id": 169,
    "name": "Mouse óptico USB",
    "short_description": "Mouse óptico USB compacto y ergonómico, con sensibilidad precisa. ",
    "images": "Imagenes/49.png"
  },
  {
    "id": 179,
    "name": "Teclado estándar Maxell KB-90",
    "short_description": "Teclado estándar Maxell KB-90, diseño ergonómico y teclas de respuesta rápida.",
    "images": "Imagenes/50.png"
  },
  {
    "id": 181,
    "name": "AUDIFONO ONE MOBILE BLUETOOTH",
    "short_description": "Audífono Bluetooth One Mobile — auricular inalámbrico",
    "images": "Imagenes/51.png"
  },
  {
    "id": 182,
    "name": "Maxell FUS-9 Audífonos Fusion+ Fury",
    "short_description": "Audífonos Fusion+ Fury de Maxell FUS-9 — diseño over-ear/cuero",
    "images": "Imagenes/52.png"
  },
  {
    "id": 190,
    "name": "Maxell Audífonos de Niños",
    "short_description": "Maxell Audífonos de Niños, diseño compacto y colorido, ajuste cómodo.",
    "images": "Imagenes/53.png"
  },
  {
    "id": 193,
    "name": "Maxell KIDz Small Size Audífonos Plegables Morado",
    "short_description": "Audífonos plegables para niños de tamaño reducido, en color morado.",
    "images": "Imagenes/54.png"
  },
  {
    "id": 196,
    "name": "SMI EM2180W Monitor 21,45'' FullHD 1",
    "short_description": "Monitor SMI EM2180W de 21,45 pulgadas con resolución Full HD (1920x1080).",
    "images": "Imagenes/55.png"
  },
  {
    "id": 199,
    "name": "SMI EM247CW Monitor 24\" FullHD",
    "short_description": "Monitor SMI EM247CW de 24 pulgadas con resolución Full HD (1920x1080).",
    "images": "Imagenes/56.png"
  },
  {
    "id": 200,
    "name": "SMI EM27V1W Monitor 27\" FullHD",
    "short_description": "Monitor SMI EM27V1W de 27 pulgadas con resolución Full HD (1920x1080).",
    "images": "Imagenes/57.png"
  },
  {
    "id": 202,
    "name": "SMI EM27M6W Monitor 27\" Curvo Salida de Audio",
    "short_description": "SMI EM27M6W Monitor  27\" Curvo FullHD 1920x1080 @165 Hz , 2xHDMI",
    "images": "Imagenes/58.png"
  },
  {
    "id": 205,
    "name": "SMI EM32M0W Monitor 32\" GAMING, Salida de Audio",
    "short_description": "SMI EM32M0W Monitor 32\" GAMING CURVO FullHD , DP, Salida de Audio, Bocinas",
    "images": "Imagenes/59.png"
  },
  {
    "id": 18,
    "name": "DISCO DURO SEAGATE BARRACUDA HDD",
    "short_description": "SEAGATE BARRACUDA. Tamaño del HDD: 3.5\", Capacidad del HDD: 1000 GB.",
    "images": "Imagenes/60.png"
  },
  {
    "id": 295,
    "name": "CPU INTEL PENTIUM GOLD G6400",
    "short_description": "Procesador Intel Pentium Gold G6400, 2 núcleos, 4 hilos, frecuencia base de 4.0 GHz..",
    "images": "Imagenes/61.png"
  },
  {
    "id": 299,
    "name": "SP MEMORIA DDR4-3200,CL22,UDIMM,8GB",
    "short_description": "Memoria RAM SP DDR4-3200, CL22, UDIMM, 8GB",
    "images": "Imagenes/62.png"
  },
  {
    "id": 297,
    "name": "Gigabyte Placa Base H510M H V2 mATX 1200",
    "short_description": "Gigabyte Placa Base H510M H V2 mATX 1200",
    "images": "Imagenes/63.png"
  },
  {
    "id": 301,
    "name": "Tooq Fuente Alim. Bitensión TQEP-500S-INT 500W",
    "short_description": "Tooq Fuente de Alimentación Bitensión TQEP-500S-INT 500W",
    "images": "Imagenes/64.png"
  },
  {
    "id": 305,
    "name": "ROUTER TP-LINK TL-WR841N 300Mbps WIRELESS",
    "short_description": "Router inalámbrico N a 300 Mbps marca TP-LINK, modelo TL-WR841N.",
    "images": "Imagenes/65.png"
  },
  {
    "id": 307,
    "name": "Sistema Solar Hibrido 3KW",
    "short_description": "Kit solar 3kW: 3 paneles bifaciales de 610 W.",
    "images": "Imagenes/66.png"
  }
]

def get_product_with_image(product_id):
    for producto in PRODUCTS_JSON:
        if producto.get("id") == product_id:
            # Copiar para no mutar la estructura original
            result = producto.copy()
            # Normalizar título
            if "name" not in result:
                result["name"] = result.get("name")

            img_path = result.get("images")
            img = None
            if img_path:
                try:
                    img = Image.open(img_path).convert("RGB")
                except Exception:
                    img = None

            result["images"] = img
            return result
    return None

