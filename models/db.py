from peewee import SqliteDatabase


db = SqliteDatabase("database.db")

def init_db():
    from .user import User
    from .terrenos import terreno, propietario, inquilino, construccion, ventas_terreno
    from  .proyectos import Proyectos
    db.connect()
    db.create_tables([User,Proyectos,terreno, propietario, inquilino,construccion, ventas_terreno], safe=True)
