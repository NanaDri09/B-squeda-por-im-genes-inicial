from PIL import Image
import Imagenes


SceneXplain = [
  {
    "id": 63,
    "name": "APlus Batería 12V/7A",
    "short_description": "APlus Batería 12V/7A",
    "images": "Imagenes/1.png",
    "scene_description": "In a minimalist and sleek setting, the focal point is a robust 12V 12Ah UPS battery, adorned with a striking red label that demands attention. Surrounding this centerpiece are various elements that complement its industrial aesthetic. To the top left, a symbol of addition on a white backdrop..."
  },
  {
    "id": 66,
    "name": "APlus UPS Backup 600VA para PC escritorio",
    "short_description": "UPS Backup de 600VA, marca Aplus para PC escritorio.",
    "images": "Imagenes/2.png",
    "scene_description": "A sleek black power strip sits prominently in the center, featuring a row of multiple outlets along its length. Connected to it is a sturdy power cord extending outwards, ready to supply electricity to various devices. Positioned on top of the power strip, an APC power supply with two outlets is..."
  },
  {
    "id": 94,
    "name": "APlus PlusGuard 4-30A Protector de Voltaje Alambrado 30A 110V",
    "short_description": "APlus PlusGuard 4-30A Protector de Voltaje Alambrado 30A 110V",
    "images": "Imagenes/3.png",
    "scene_description": "In a modern technological setup, the focal point is a sleek black power supply unit housing multiple outlets for various electronic devices. Adjacent to it, a USB to SD card adapter with a plus design offers versatile connectivity options. To the opposite corner, a black wireless router,..."
  },
  {
    "id": 101,
    "name": "MAXELL BATERÍA ALCALINA AAA 2PK BLISTER LR03",
    "short_description": "BATERÍA ALCALINA AAA 2PK BLISTER LR03",
    "images": "Imagenes/4.png",
    "scene_description": "A product display showcases an assortment of Maxell alkaline batteries, with a particular focus on AA batteries. The center of the scene prominently features a two-pack of AA batteries, enclosed within the distinctive Maxell packaging. Surrounding this central image are additional depictions of..."
  },
  {
    "id": 104,
    "name": "Batería alcalina tipo C  Maxell 2pk LR14",
    "short_description": "BATERÍA ALCALINA TIPO C 2PK LR14",
    "images": "Imagenes/5.png",
    "scene_description": "In a minimalist setting against a pristine white backdrop, various battery products are prominently displayed. The arrangement showcases an array of power sources, including individual alkaline batteries, a multi-pack of batteries, and a striking can of \"Maxx Alkaline\" with its distinctive..."
  },
  {
    "id": 220,
    "name": "Maxell 6LF22-6LR61 1PK Batería Alcalina",
    "short_description": "Batería alcalina de alto rendimiento",
    "images": "Imagenes/6.png",
    "scene_description": "In the realm of power and energy, a cluster of batteries takes center stage in a pristine white environment. Among them, a package boldly proclaims the word \"Maxal,\" its metallic sheen catching the light. Surrounding this focal point, various batteries with different color schemes and labels add to..."
  },
  {
    "id": 223,
    "name": "Maxell LR20 2PK Batería Alcalina",
    "short_description": "Batería alcalina de tamaño LR20, paquete de 2 unidades",
    "images": "Imagenes/7.png",
    "scene_description": "A utilitarian scene unfolds in the depiction of a variety of battery products displayed against a crisp white backdrop. The focal point of the composition lies in the center, where a sturdy pack of alkaline batteries rests prominently on a shelf, ready for use in powering a myriad of electronic..."
  },
  {
    "id": 262,
    "name": "Bateria alcalina AAA Maxell 5PK 1,5v",
    "short_description": "Batería alcalina de tamaño AAA, paquete de 5 unidades, 1,5 V",
    "images": "Imagenes/8.png",
    "scene_description": "The image showcases an arrangement of various types and quantities of batteries set against a plain white backdrop. Among them, two standard AA batteries and a solitary gold-colored alkaline battery occupy the central focus. The golden alkaline battery exudes a sense of uniqueness amidst the..."
  },
  {
    "id": 265,
    "name": "Bateria Alcalina AA Maxell 2PK LR6",
    "short_description": "Bateria alcalina duradera de tamaño LR6",
    "images": "Imagenes/9.png",
    "scene_description": "In a stark and minimalist composition, a collection of AA batteries dominates the frame against a pristine white backdrop. The center of attention is a trio of AA batteries, arranged in a neat row and exuding a polished metallic sheen. Surrounding this focal point, various batteries are scattered..."
  },
  {
    "id": 274,
    "name": "Batería AGM, Upower,12V 7A MU-UPS 7 2-12S F1 segurity (2)",
    "short_description": "Bateria upowe AGM de 12 V, 7 Ah, modelo MU-UPS 7 con configuración 2-12S.",
    "images": "Imagenes/10.png",
    "scene_description": "On a pristine white background, a robust and reliable U-Power battery appears in all its glory, ready to provide energy in any situation. The battery, marked with a vibrant green label, stands out as a symbol of power and longevity. Surrounding the central battery, various components and details..."
  },
  {
    "id": 308,
    "name": "Sistema Solar Hibrido 5KW",
    "short_description": "Kit  solar kW: 5 paneles bifaciales de 610 W, Inversor hibrido 5kW y tensión 110v/220v.",
    "images": "Imagenes/11.png",
    "scene_description": "The image showcases a cutting-edge 3 - 30 kW hybrid solar power system, blending traditional and modern technologies to harness renewable energy efficiently. In the center, a high-quality solar panel proudly displays the words \"3 - 4 kW hybrid,\" highlighting the system's power capacity and..."
  },
  {
    "id": 84,
    "name": "Taurus Turbo 1000 Ventilador",
    "short_description": "Ventilador 16\" 30% más aire 127V 45W",
    "images": "Imagenes/12.png",
    "scene_description": "An elegant black fan, mounted on a sleek stand, takes center stage against a pristine white backdrop. The fan's intricate design is highlighted by the contrast with the simple background, drawing the viewer's eye to its graceful shape and delicate detailing.\n\nSurrounding the central image, the top..."
  },
  {
    "id": 166,
    "name": "Taurus Austros Ventilador de Pedestal 16''",
    "short_description": "Ventilador 16\" tres velocidades, menos ruido",
    "images": "Imagenes/13.png",
    "scene_description": "The image showcases a minimalist setup with a focus on a sleek, white fan mounted on a stand, all set against a clean white backdrop. The fan's design exudes simplicity and elegance, complemented by its seamless integration into the pristine surroundings. The fan itself stands out as a stylish and..."
  },
  {
    "id": 233,
    "name": "Ventilador de Techo Negro y dorado Royal 56¨",
    "short_description": "Ventilador de Techo Negro y dorado, marca Royal de 56¨",
    "images": "Imagenes/14.png",
    "scene_description": "The room features an elegant ceiling fan with a golden finish and sleek black blades. The central piece gracefully circulates the air, enhancing the room's comfort and style. Surrounding the fan, complementary design elements are displayed in the form of a gold and black clock and another variation..."
  },
  {
    "id": 268,
    "name": "Taurus Silent Power Ventilador",
    "short_description": "Ventilador de 18\"Pedestal y soporte de pared, potencia 75W TECNOLOGÍA ECOJET.",
    "images": "Imagenes/15.png",
    "scene_description": "A sleek and elegant black fan stands gracefully on a sturdy base against a pristine white backdrop, emanating a sense of refined sophistication. The fan's intricate design showcases a blend of functionality and artistry, with delicate patterns adorning its surface and enhancing its visual..."
  },
  {
    "id": 167,
    "name": "Taurus Stardust Ventilador",
    "short_description": "Ventilador compacto con diseño elegante y flujo de aire eficiente",
    "images": "Imagenes/16.png",
    "scene_description": "In a minimalist room with a stark white aesthetic, a sleek table fan on a white stand stands out as the focal point. The fan's pristine white frame and contrasting black blades exude a sense of modern sophistication against the pristine background. Surrounding this centerpiece, other elements blend..."
  },
  {
    "id": 277,
    "name": "Aire Acondicionado Selectron tipo Split 12000 BTU",
    "short_description": "Aire Acondicionado Selectron tipo Split 12000 BTU",
    "images": "Imagenes/17.png",
    "scene_description": "The image features a collection of air conditioning units and a fan, arranged against a clean, white backdrop. The central focus is on a sleek, modern split air conditioner, its design emphasizing functionality and efficiency. Positioned nearby is a sturdy fan, ready to provide additional cooling..."
  },
  {
    "id": 291,
    "name": "PROTECTOR VOLTAJE 30A I-527 MOLD (220 V) Aplus",
    "short_description": "PROTECTOR VOLTAJE 30A (220 V)",
    "images": "Imagenes/18.png",
    "scene_description": "The image depicts a minimalist composition featuring various white electronic devices set against a plain white backdrop. In the center, a sequence of alternating current (AC) and direct current (DC) symbols are displayed above the word \"magma.\" The symbol \"AC\" is followed by \"DC\" in a repeating..."
  },
  {
    "id": 11,
    "name": "PREMIER LAVADORA SEMI-AUTOMATICA 6KG.",
    "short_description": "LAVADORA SEMI-AUTOMATICA 6KG. Doble tina, centrifugado 4Kg,",
    "images": "Imagenes/19.png",
    "scene_description": "The image depicts a series of washing machines set against a pristine white backdrop. Each machine shares a similar design with subtle variations in color and detailing. The central washing machine is prominently displayed, featuring a distinctive label that catches the eye. Surrounding it, similar..."
  },
  {
    "id": 13,
    "name": "PREMIER SOPORTE DE PARED PARA TV (32\" - 80\").",
    "short_description": "SOPORTE DE PARED PREMIER funcional para televisores (32\" - 80\").",
    "images": "Imagenes/20.png",
    "scene_description": "In a modern living room that exudes minimalistic sophistication, a sleek TV wall mount takes center stage, housing a flat-screen TV with a slim profile. The TV, mounted securely on the black frame with two brackets, commands attention with its crisp display and elegant design. The surrounding space..."
  },
  {
    "id": 32,
    "name": "SELECTRON TV 50\" 4K SMART ISDBT BLUETOOTH, ANDROID 11.",
    "short_description": "Televisor de 50\",  resolución 4K  SMART.Androide 11",
    "images": "Imagenes/21.png",
    "scene_description": "The high-definition smart TV from Samsung occupies the visual focus of the room, its sleek design and impressive display capabilities on full show. The screen presents a vibrant and immersive scene of a young woman gracefully surfing the undulating waves of the ocean. Her poised posture and the..."
  },
  {
    "id": 33,
    "name": "TV SELECTRON  65\" 4K SMART ISDBT BLUETOOTH, ANDROID 11.",
    "short_description": "SELECTRON TV 65\" 4K SMART ISDBT BLUETOOTH, ANDROID 11.",
    "images": "Imagenes/22.png",
    "scene_description": "In a modern living room adorned with sleek technology, a stunning 65-inch Samsung UHD 4K Smart TV takes center stage, showcasing vibrant visuals on its expansive screen. Adjacent to this centerpiece, an Amazon HD 4K Android TV complements the entertainment setup with its own array of features. The..."
  },
  {
    "id": 34,
    "name": "SELECTRON TV 43\" FHD SMART ISDBT BLUETOOTH, ANDROID 11.",
    "short_description": "SELECTRON TV 43\" FHD SMART ISDBT BLUETOOTH, ANDROID 11.",
    "images": "Imagenes/23.png",
    "scene_description": "The scene depicts a dynamic display of surfing action captured on a 43-inch smart TV screen. The central focus of the image shows a skilled surfer effortlessly riding a wave on his surfboard, showcasing his agility and balance. Surrounding this captivating scene are different perspectives of the..."
  },
  {
    "id": 111,
    "name": "Taurus Hair Pro Cortador De Pelo",
    "short_description": "Taurus Hair Pro Cortador De Pelo",
    "images": "Imagenes/24.png",
    "scene_description": "A sleek and modern black hair clipper gleams against a pristine white backdrop, embodying simplicity and precision in design. The clipper, a staple tool for grooming and styling, exudes a sense of professional efficiency and innovation. Its clean lines and dark color palette suggest a focus on..."
  },
  {
    "id": 123,
    "name": "Taurus Lanche Max 2 Sandwichera 2 Panes",
    "short_description": "Sandwichera de 2 Panes marca Taurus Lanche Max 2. Practica y compacta",
    "images": "Imagenes/25.png",
    "scene_description": "A minimalist scene unfolds against a pristine white backdrop, focusing on a prominent white sandwich maker at its core. Adjacent to this appliance, a sleek white bread maker with a distinctive green button adds to the modern aesthetic. A white box with a matching lid rests off-center, contributing..."
  },
  {
    "id": 126,
    "name": "Taurus Leonis Tostador Inoxidable de Pan",
    "short_description": "Taurus Leonis Tostador Inoxidable de Pan",
    "images": "Imagenes/26.png",
    "scene_description": "In the heart of the composition rests a sleek black and silver toaster, its modern design contrasting sharply against the pristine white backdrop. The toaster exudes a sense of functionality and sophistication, with its clean lines and minimalist aesthetic drawing the eye to its sleek form.\n\nIn the..."
  },
  {
    "id": 129,
    "name": "Taurus Remoline Batidora de Inmersión",
    "short_description": "Taurus Remoline Batidora de Inmersión",
    "images": "Imagenes/27.png",
    "scene_description": "A sleek and modern blender takes center stage in this scene, accompanied by a variety of kitchen items scattered around it. In the top left corner, a white electric toothbrush with a protective lid rests on a surface, contrasting with the functional appearance of the blender below it.\n\nOn the top..."
  },
  {
    "id": 139,
    "name": "Selectron TV 32\" Smart TV",
    "short_description": "TELEVISOR SELECTRON SLE-32E00 SMART TV 32″ HD ANDROID 13.",
    "images": "Imagenes/28.png",
    "scene_description": "In a captivating juxtaposition, the scene unfolds with a blend of modern technology and outdoor adventure. A sleek Samsung 32-inch smart TV, featuring HD capabilities, commands attention in the top left corner, showcasing its cutting-edge display.\n\nCenter stage, a dynamic composition captures a man..."
  },
  {
    "id": 141,
    "name": "Royal Olla Reina",
    "short_description": "Royal Olla de presión eléctrica 6L Reina",
    "images": "Imagenes/29.png",
    "scene_description": "In the heart of this pristine white canvas, a stainless steel coffee maker proudly displays the word \"Royal,\" exuding an air of elegance and sophistication. Surrounding this centerpiece are various kitchen appliances, each embodying a sleek and modern aesthetic.\n\nIn the top left corner, a black and..."
  },
  {
    "id": 147,
    "name": "Premier Cafetera Eléctrica",
    "short_description": "Premier Cafetera para Expreso Eléctrica 6 Tazas. Modelo: CM-8499",
    "images": "Imagenes/30.png",
    "scene_description": "A sleek and modern black coffee maker takes center stage against a pristine white backdrop, exuding an aura of efficiency and elegance. The top left and top right corners mirror the central focus, showcasing the coffee maker in all its minimalist glory.\n\nIn the bottom left corner, a solitary black..."
  },
  {
    "id": 149,
    "name": "TAURUS EVAN LICUADORA",
    "short_description": "Licuadora compacta y potente, ideal para preparar batidos y purés diarios.",
    "images": "Imagenes/31.png",
    "scene_description": "In a sleek and minimalist setting, a pristine white blender stands on a seamless white backdrop, exuding an aura of modern simplicity. The top corners reveal the same blender model, adorned with its distinctive lid, seamlessly integrated into the pristine white surroundings. The bottom corners..."
  },
  {
    "id": 158,
    "name": "Taurus Citrix Exprimidor de Jugos con Jarra De Vidrio",
    "short_description": "Exprimidor de cítricos y jugos con jarra de vidrio.",
    "images": "Imagenes/32.png",
    "scene_description": "In a vibrant kitchen setting, an array of essential culinary tools can be observed. Positioned prominently in the visual center is a multifunctional food processor, adorned with striking orange and black lids. The top left corner features a sleek orange juicer resting on a pristine white surface,..."
  },
  {
    "id": 178,
    "name": "REGLETA CON PROTECTOR DE VOLTAJE Y USB",
    "short_description": "Regleta de enchufes con protector de sobretensión y puerto(s) USB integrados.",
    "images": "Imagenes/33.png",
    "scene_description": "The sleek black power strip featured in the image is designed with practicality and convenience in mind. Equipped with multiple outlets and USB ports, this device allows for the simultaneous charging of various electronic devices. In the top left corner, a power strip is depicted with two plugs..."
  },
  {
    "id": 253,
    "name": "LAVADORA SEMI AUTOMATICA, MILEXUS, ML-WM-7KGS",
    "short_description": "Lavadora semiautomática Milexus ML-WM-7KGS, capacidad de 7 kg",
    "images": "Imagenes/34.png",
    "scene_description": "In a modern laundry room setting, a sleek white washing machine stands prominently, with a vibrant blue door adding a pop of color. The machine's front prominently displays the brand \"Millexus,\" suggesting a fusion of reliability and luxury in its design. Surrounding this central feature are..."
  },
  {
    "id": 271,
    "name": "Taurus Juliette Secadora de Cabello",
    "short_description": "Secadora de Cabello Marca Taurus modelo Juliette.",
    "images": "Imagenes/35.png",
    "scene_description": "In a minimalist setting, a sleek and modern purple hair dryer takes center stage against a plain white backdrop. The hair dryer features a streamlined design with a vibrant purple color scheme, exuding a sense of contemporary style and functionality.\n\nSubtle variations emerge in the surrounding..."
  },
  {
    "id": 280,
    "name": "Hidro Lavadora COOFIX 1400PSI",
    "short_description": "idrolavadora COOFIX de alta presión 1400 PSI, ideal para limpieza de terrazas.",
    "images": "Imagenes/36.png",
    "scene_description": "The image presents a collection of yellow and black tools against a stark white background. Among the tools depicted are a pressure washer adorned with the word \"cofix,\" a power tool featuring a handle, a laser level, and another tool labeled \"fix.\" Each tool is designed with a yellow and black..."
  },
  {
    "id": 283,
    "name": "Premier Bomba de Agua 1HP",
    "short_description": "Bomba de Agua de 1HP Marca Premier, altura máxima de impulso 48m",
    "images": "Imagenes/37.png",
    "scene_description": "A minimalist composition showcases mechanical elements in shades of blue and black against a pristine white backdrop. The focal point of the image is a sturdy centrifugal pump, its robust form exuding reliability and functionality. Surrounding this central feature are various components, including..."
  },
  {
    "id": 284,
    "name": "CR-Turbo Bomba de Agua 1/2 HP, 110V/60Hz",
    "short_description": "Bomba de agua CR-Turbo de 1/2 HP, compatible con 110V/60Hz",
    "images": "Imagenes/38.png",
    "scene_description": "The image showcases a variety of mechanical components against a pristine white backdrop, each contributing to a functional and industrial aesthetic. The central focus is a detailed close-up of a robust blue electric motor, its intricate inner workings on full display.\n\nIn the top left corner, a..."
  },
  {
    "id": 287,
    "name": "ROYAL RFH35 NEVERA HORIZONTAL 3,5 PIES - 100L",
    "short_description": "NEVERA HORIZONTAL 3,5 PIES - 100L, marca ROYAL, modelo RFH35.",
    "images": "Imagenes/39.png",
    "scene_description": "In a sterile laboratory environment, a pristine white freezer labeled \"bp guide id\" stands prominently in the center, exuding an air of scientific precision. Surrounding this focal point, various white refrigeration units are scattered, each bearing distinct markings such as \"bpb\" and \"o-guide id.\"..."
  },
  {
    "id": 289,
    "name": "ROYAL RWA090 LAVADORA AUTOMATICA 9KG",
    "short_description": "-Lavadora automática de 9 kilos, ahorra agua y energía.",
    "images": "Imagenes/40.png",
    "scene_description": "The image showcases a variety of washing machines set against a clean, white backdrop. Each washing machine flaunts a distinct color scheme, ranging from black and gray to gray and black, emphasizing their sleek and modern design. In the center of the composition, a stylish laptop bag in shades of..."
  },
  {
    "id": 293,
    "name": "REGLETA CON PROTECCION DE SOBRECARGA 10A, 4 SALIDAS, CABLE DE 1 M",
    "short_description": "APlus PlusExtend 1-10A-10M Regleta con Protección de Sobrecarga.",
    "images": "Imagenes/41.png",
    "scene_description": "The image captures a standard black power strip outfitted with four outlets, showcasing a practical and functional design suitable for powering multiple devices simultaneously. At the center of the power strip, a vibrant red cord extends outward, adding a pop of color against the black backdrop...."
  },
  {
    "id": 303,
    "name": "Caja decodificadora HH JD-TVB-202201",
    "short_description": "Caja descodificadora alta definición, 90-264V/60hz, control remoto, cable HDMI",
    "images": "Imagenes/42.png",
    "scene_description": "The image depicts a collection of electronic devices and accessories. At the center, a sleek black box houses a TV receiver, complemented by a black power bank with a distinctive logo displayed on its surface in the top-left corner. In the top-right corner, another black box showcases a TV screen..."
  },
  {
    "id": 24,
    "name": "APC Back-UPS BVN650M1 BATTERY BACKUP & SURGE PROTECTOR.",
    "short_description": "APC Back-UPS BVN650M1 BATTERY BACKUP & SURGE PROTECTOR.",
    "images": "Imagenes/43.png",
    "scene_description": "The image depicts a utilitarian black power strip with multiple outlets, accompanied by a cord attached to it. The power strip is set against a background of a soft and textured carpet, emphasizing its functionality within an indoor setting. Surrounding the central power strip are various objects..."
  },
  {
    "id": 22,
    "name": "PROCESADOR INTEL COREI3-10105 (CACHÉ DE 6M, HASTA 4.4 GHz).",
    "short_description": "PROCESADOR INTEL COREI3-10105 (CACHÉ DE 6M, HASTA 4.4 GHz).",
    "images": "Imagenes/44.png",
    "scene_description": "An intriguing display of computer hardware is depicted in this scene, showcasing various components and accessories. At the focal point lies an Intel Core 2 Duo CPU snugly nestled within its accompanying box. Surrounding this central piece, multiple identical laptops are neatly arranged in two..."
  },
  {
    "id": 23,
    "name": "COMBO TECLADO RATON LOGITECH MK120 USB NEGRO",
    "short_description": "Logitech MK120 Combo con Teclado y Ratón con Cable para Windows.",
    "images": "Imagenes/45.png",
    "scene_description": "The stark contrast between the black computer keyboard and mouse against the pristine white background emphasizes the simplicity and sleekness of modern technology. The keyboard's keys, arranged in neat rows, exude a sense of precision and order, while the mouse's smooth curves offer a tactile..."
  },
  {
    "id": 25,
    "name": "ADATA MEMORIA USB C008 64GB USB 2.0 BLANCO - AZUL.",
    "short_description": "ADATA LAPIZ USB C008 64GB USB 2.0 BLANCO - AZUL.",
    "images": "Imagenes/46.png",
    "scene_description": "A sleek and modern data storage device, the Adata USB flash drive, features a sophisticated color scheme of blue and white. Surrounding this central object, a Nintendo gaming console dominates the top left corner, replicating the iconic brand name multiple times. To the top right, a white and blue..."
  },
  {
    "id": 31,
    "name": "GEMBIRD CONECTOR RJ45 CAT.6 FTP (100 UDS).",
    "short_description": "GEMBIRD CONECTOR RJ45 CAT.6 FTP (100 UDS).",
    "images": "Imagenes/47.png",
    "scene_description": "In the heart of a network infrastructure setup, a cluster of RJ-45 connectors populate the image, exuding a sense of connectivity and data transfer. The central focus lies on a dense arrangement of RJ-45 connectors, symbolizing the intricacy of modern communication systems. Surrounding this central..."
  },
  {
    "id": 88,
    "name": "Maxell CA-MOWR-MXG Gaming M",
    "short_description": "Maxell CA-MOWR-MXG Gaming M",
    "images": "Imagenes/48.png",
    "scene_description": "The image depicts a sleek and high-tech gaming mouse, the Maxell MX5, designed with a striking combination of red and black colors. The central focus showcases the mouse's ergonomic design and customizable buttons, perfect for enhancing gameplay performance. Surrounding the central image are..."
  },
  {
    "id": 169,
    "name": "Mouse óptico USB",
    "short_description": "Mouse óptico USB compacto y ergonómico, con sensibilidad precisa. ",
    "images": "Imagenes/49.png",
    "scene_description": "In the heart of the composition, a sleek and modern black computer mouse takes center stage, highlighting its smooth curves and intricate details. The device exudes a sense of functionality and efficiency, with its buttons and scroll wheel clearly visible in crisp detail. Its glossy surface..."
  },
  {
    "id": 179,
    "name": "Teclado estándar Maxell KB-90",
    "short_description": "Teclado estándar Maxell KB-90, diseño ergonómico y teclas de respuesta rápida.",
    "images": "Imagenes/50.png",
    "scene_description": "Displayed on a stark white canvas, a sleek and modern black computer keyboard exudes a minimalist aesthetic. Its keys, arranged in the familiar QWERTY layout, reflect a soft glow under the ambient lighting. The cable connecting the keyboard to an unseen device hints at functionality and utility...."
  },
  {
    "id": 181,
    "name": "AUDIFONO ONE MOBILE BLUETOOTH",
    "short_description": "Audífono Bluetooth One Mobile — auricular inalámbrico",
    "images": "Imagenes/51.png",
    "scene_description": "Amidst the digital realm, a sleek pair of black wireless earphones serves as the focal point of this modern tableau. The earphones, exuding a sense of cutting-edge technology, offer users a seamless audio experience with their wireless design. Towards the top right corner, a pair of wireless..."
  },
  {
    "id": 182,
    "name": "Maxell FUS-9 Audífonos Fusion+ Fury",
    "short_description": "Audífonos Fusion+ Fury de Maxell FUS-9 — diseño over-ear/cuero",
    "images": "Imagenes/52.png",
    "scene_description": "In a sleek and modern showcase of audio technology, a pair of black and red Maxell Fusion earphones steals the spotlight. With a focus on both style and functionality, these in-ear gems exude a premium aura. The earphones are neatly packaged in a design-conscious container, highlighting their..."
  },
  {
    "id": 190,
    "name": "Maxell Audífonos de Niños",
    "short_description": "Maxell Audífonos de Niños, diseño compacto y colorido, ajuste cómodo.",
    "images": "Imagenes/53.png",
    "scene_description": ""
  },
  {
    "id": 193,
    "name": "Maxell KIDz Small Size Audífonos Plegables Morado",
    "short_description": "Audífonos plegables para niños de tamaño reducido, en color morado.",
    "images": "Imagenes/54.png",
    "scene_description": ""
  },
  {
    "id": 196,
    "name": "SMI EM2180W Monitor 21,45'' FullHD 1",
    "short_description": "Monitor SMI EM2180W de 21,45 pulgadas con resolución Full HD (1920x1080).",
    "images": "Imagenes/55.png",
    "scene_description": ""
  },
  {
    "id": 199,
    "name": "SMI EM247CW Monitor 24\" FullHD",
    "short_description": "Monitor SMI EM247CW de 24 pulgadas con resolución Full HD (1920x1080).",
    "images": "Imagenes/56.png",
    "scene_description": ""
  },
  {
    "id": 200,
    "name": "SMI EM27V1W Monitor 27\" FullHD",
    "short_description": "Monitor SMI EM27V1W de 27 pulgadas con resolución Full HD (1920x1080).",
    "images": "Imagenes/57.png",
    "scene_description": ""
  },
  {
    "id": 202,
    "name": "SMI EM27M6W Monitor 27\" Curvo Salida de Audio",
    "short_description": "SMI EM27M6W Monitor  27\" Curvo FullHD 1920x1080 @165 Hz , 2xHDMI",
    "images": "Imagenes/58.png",
    "scene_description": ""
  },
  {
    "id": 205,
    "name": "SMI EM32M0W Monitor 32\" GAMING, Salida de Audio",
    "short_description": "SMI EM32M0W Monitor 32\" GAMING CURVO FullHD , DP, Salida de Audio, Bocinas",
    "images": "Imagenes/59.png",
    "scene_description": ""
  },
  {
    "id": 18,
    "name": "DISCO DURO SEAGATE BARRACUDA HDD",
    "short_description": "SEAGATE BARRACUDA. Tamaño del HDD: 3.5\", Capacidad del HDD: 1000 GB.",
    "images": "Imagenes/60.png",
    "scene_description": ""
  }
]