from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# ---------------------------------------------------------
# 1. TABLA: games (Equivalente a la entidad GameProject de Redux)
# ---------------------------------------------------------
class GameModel(db.Model):
    __tablename__ = 'games'

    id = db.Column(db.String(50), primary_key=True) # Ej: "game-carcassonne-01"
    name = db.Column(db.String(150), nullable=False)
    folder_name = db.Column(db.String(100), nullable=False)
    base_directory = db.Column(db.String(255), nullable=False)
    total_assets = db.Column(db.Integer, default=0)
    scale = db.Column(db.Float, default=1.0)
    status = db.Column(db.String(30), default='active') # active, archived, processing
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relaciones (Equivalente a @OneToMany(mappedBy="game", cascade=CascadeType.ALL) en Java)
    inventory_items = db.relationship('InventoryItemModel', backref='game', lazy=True, cascade="all, delete-orphan")
    assets = db.relationship('GalleryAssetModel', backref='game', lazy=True, cascade="all, delete-orphan")
    chat_messages = db.relationship('AIChatMessageModel', backref='game', lazy=True, cascade="all, delete-orphan")


# ---------------------------------------------------------
# 2. TABLA: inventory_items (Equivalente al inventorySlice)
# ---------------------------------------------------------
class InventoryItemModel(db.Model):
    __tablename__ = 'inventory_items'

    id = db.Column(db.String(50), primary_key=True)
    game_id = db.Column(db.String(50), db.ForeignKey('games.id'), nullable=False) # Llave foránea
    name = db.Column(db.String(150), nullable=False)
    element_type = db.Column(db.String(50), default='custom') # card, miniature, token, etc.
    geometry = db.Column(db.String(30), default='rectangular') # rectangular, cylindrical, organic
    quantity = db.Column(db.Integer, default=1)
    unique = db.Column(db.Boolean, default=False)
    width_mm = db.Column(db.Float, default=0.0)
    length_mm = db.Column(db.Float, default=0.0)
    height_mm = db.Column(db.Float, default=0.0)
    sleeve_type = db.Column(db.String(30), default='none') # none, standard, premium
    protection_level = db.Column(db.String(20), default='normal')


# ---------------------------------------------------------
# 3. TABLA: gallery_assets (Equivalente al imagesSlice / STL y fotos)
# ---------------------------------------------------------
class GalleryAssetModel(db.Model):
    __tablename__ = 'gallery_assets'

    id = db.Column(db.String(50), primary_key=True)
    game_id = db.Column(db.String(50), db.ForeignKey('games.id'), nullable=False)
    filename = db.Column(db.String(200), nullable=False)
    relative_path = db.Column(db.String(255), nullable=False)
    url = db.Column(db.String(255), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    asset_type = db.Column(db.String(30), nullable=False) # component, photo, model3d
    asset_kind = db.Column(db.String(30), nullable=False) # photo, reference, stl
    status = db.Column(db.String(30), default='ready') # pending, scanning, processing_ai, ready
    
    # Metadatos embebidos en la misma tabla (o tabla separada si crece mucho)
    poly_count = db.Column(db.Integer, default=0)
    dimensions = db.Column(db.String(50), nullable=True)
    confidence_score = db.Column(db.Float, default=1.0)
    stl_path = db.Column(db.String(255), nullable=True)


# ---------------------------------------------------------
# 4. TABLA: ai_chat_messages (Para registrar prompts e historial)
# ---------------------------------------------------------
class AIChatMessageModel(db.Model):
    __tablename__ = 'ai_chat_messages'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    game_id = db.Column(db.String(50), db.ForeignKey('games.id'), nullable=False)
    sender = db.Column(db.String(20), nullable=False) # 'user' o 'ai'
    text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# EXTRUCTURA DE LAS CARPERTAS QUE VA EN DONDE
    Aquí te indico exactamente dónde va cada archivo y componente que hemos mencionado:

# main.py (Raíz de src\forge_api)

Equivalente en Java: Tu clase principal con @SpringBootApplication y los @RestController principales o la inicialización de FastAPI. Aquí arranca la aplicación.

# domain\entities\

Equivalente en Java: Tus entidades de JPA con @Entity (los modelos de la base de datos que vimos en models.py). Aquí colocarás models.py.

# application\schemas\

Equivalente en Java: Tus DTOs o records. Aquí es donde va Pydantic (schemas.py) para validar los datos que entran y salen por la API.

# infrastructure\repositories\

Equivalente en Java: Tus interfaces que extienden de JpaRepository. Aquí pondrás las consultas a base de datos (crud.py).

# api\

Equivalente en Java: Tus controladores (@RestController). Aquí definirás los endpoints HTTP que llaman a los servicios de la capa de aplicación.

# .venv\

Equivalente en Java: El entorno de Maven/Gradle con las dependencias descargadas, pero a nivel de Python (contiene el intérprete y las librerías instaladas aisladas para este proyecto).