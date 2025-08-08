from peewee import SqliteDatabase


db = SqliteDatabase("database.db")

def init_db():
    from .user import User
    from .terrenos import terreno, propietario, inquilino, construccion, ventas_terreno
    db.connect()
    db.create_tables([User,terreno, propietario, inquilino,construccion, ventas_terreno], safe=True)
