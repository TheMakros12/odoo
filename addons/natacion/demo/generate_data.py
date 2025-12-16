import random
import os

# Configuración
num_swimmers = 1000
num_clubs = 20
photos_per_club = 50  # número de fotos disponibles por club

# Nombres y apellidos
first_names = [
    "MARCOS", "DAVID", "LUCIA", "AROA", "JOSEP", "PAULA", "DIEGO", "MARTA",
    "ANDREA", "CARLA", "SARA", "PEPE", "JUAN", "IVAN", "SELENA",
    "JORDI", "JOAN", "TICO", "AARON", "HECTOR"
]

last_names = [
    "DURA", "GASCO", "CALATAYUD", "PICOT", "MIQUEL", "GORRIS", "GONZALEZ",
    "LOZANO", "CALABUIG", "BLASCO", "NAVARRO", "MORENO", "ALVAREZ",
    "MORALES", "CASTILLO", "CARRILLO", "ALVAREZ", "TIGRAM", "MOMPARLER", "FERRANDO"
]

# Nombres de clubes
club_names = [
    "MERCEDES AQUA TEAM", "FERRARI RED WAVE", "MCLAREN SWIM PROJECT", "RED BULL WATER RACERS",
    "ALPINE BLUE STREAM", "ASTON MARTIN AQUATIC", "WILLIAMS DEEP SPEED", "SAUBER SHARKS",
    "LOTUS RIVER TEAM", "RENAULT OCEAN DRIVE", "JORDAN SPLASH FORCE", "HONDA HYDRO DYNAMICS",
    "TORO ROSSO SEA RUNNERS", "MINARDI WAVE RIDERS", "BRABHAM WATERWORKS", "BENETTON AQUA COLORS",
    "TOYOTA TIDAL PERFORMANCE", "BRAWN GP STREAMLINE", "HAAS WATER ENGINEERING", "ARROWS HYDRO RACERS"
]

# Ciudades
towns = [
    "Barcelona", "Madrid", "Valencia", "Sevilla", "Bilbao", "Zaragoza",
    "Málaga", "Granada", "Vigo", "Santander", "Alicante", "Córdoba",
    "Oviedo", "Pamplona", "Salamanca", "Burgos", "Toledo", "León",
    "Murcia", "Valladolid"
]

# Categorías adultas
categories = [
    {"id": "category_1", "name": "JOVEN_ADULTO", "min_age": 18, "max_age": 25},
    {"id": "category_2", "name": "ADULTO", "min_age": 26, "max_age": 35},
    {"id": "category_3", "name": "ADULTO_MADURO", "min_age": 36, "max_age": 45},
    {"id": "category_4", "name": "VETERANO", "min_age": 46, "max_age": 55},
    {"id": "category_5", "name": "SENIOR", "min_age": 56, "max_age": 65}
]

# Carpeta demo
demo_folder = os.path.dirname(os.path.abspath(__file__))

# --- Crear categories.xml ---
xml_categories_file = os.path.join(demo_folder, "categories.xml")
with open(xml_categories_file, "w", encoding="utf-8") as f:
    f.write("<odoo>\n    <data>\n\n")
    for cat in categories:
        f.write(f'        <record id="natacion.{cat["id"]}" model="natacion.category">\n')
        f.write(f'            <field name="name">{cat["name"]}</field>\n')
        f.write(f'            <field name="minimum_age">{cat["min_age"]}</field>\n')
        f.write(f'            <field name="maximum_age">{cat["max_age"]}</field>\n')
        f.write(f'        </record>\n\n')
    f.write("    </data>\n</odoo>\n")
print(f"Archivo categories.xml generado en {demo_folder}")

# --- Crear clubs.xml ---
xml_clubs_file = os.path.join(demo_folder, "clubs.xml")
club_photos = {}  # Diccionario para asociar club → lista de fotos disponibles
with open(xml_clubs_file, "w", encoding="utf-8") as f:
    f.write("<odoo>\n    <data>\n\n")
    for i in range(num_clubs):
        club_id = f"natacion.club_club{i+1}"
        f.write(f'        <record id="{club_id}" model="natacion.club">\n')
        f.write(f'            <field name="name">{club_names[i]}</field>\n')
        f.write(f'            <field name="town">{towns[i]}</field>\n')
        f.write(f'        </record>\n\n')
        
        # Lista de fotos para este club (carpeta "escudos")
        photos = [f"natacion/demo/escudos/{i+1:02}_{j+1:02}.jpg" for j in range(photos_per_club)]
        club_photos[club_id] = photos
    f.write("    </data>\n</odoo>\n")
print(f"Archivo clubs.xml generado en {demo_folder}")

# --- Preparar fotos de nadadores ---
swimmer_photos_folder = os.path.join(demo_folder, "caras")
swimmer_photos_list = sorted([f for f in os.listdir(swimmer_photos_folder) if f.lower().endswith(".jpg")])
num_swimmer_photos = len(swimmer_photos_list)

# --- Crear swimmers.xml ---
xml_swimmers_file = os.path.join(demo_folder, "swimmers.xml")
with open(xml_swimmers_file, "w", encoding="utf-8") as f:
    f.write("<odoo>\n    <data>\n\n")
    for i in range(num_swimmers):
        name = f"{random.choice(first_names)} {random.choice(last_names)} {random.choice(last_names)}"
        year_birth = random.randint(1960, 2007)  # edad 18-65
        age = 2025 - year_birth

        # Asignar categoría según edad
        category_ref = ""
        for cat in categories:
            if cat["min_age"] <= age <= cat["max_age"]:
                category_ref = f"natacion.{cat['id']}"
                break

        # Asignar club aleatorio
        club_id = f"natacion.club_club{random.randint(1, num_clubs)}"

        # Foto del nadador (cíclica)
        swimmer_photo_file = swimmer_photos_list[i % num_swimmer_photos]
        photo_file = os.path.join("natacion/demo/caras", swimmer_photo_file)

        f.write(f'        <record id="natacion.swimmer_swimmer_{i}" model="natacion.swimmer">\n')
        f.write(f'            <field name="name">{name}</field>\n')
        f.write(f'            <field name="year_birth">{year_birth}</field>\n')
        f.write(f'            <field name="age">{age}</field>\n')
        f.write(f'            <field name="category_id" ref="{category_ref}"/>\n')
        f.write(f'            <field name="club_id" ref="{club_id}"/>\n')
        f.write(f'            <field name="image" type="base64" file="{photo_file}"/>\n')
        f.write(f'        </record>\n\n')
    f.write("    </data>\n</odoo>\n")
print(f"Archivo swimmers.xml generado en {demo_folder}")
