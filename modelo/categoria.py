from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False)

    def __repr__(self):
        return f"<Categoria id={self.id} nombre='{self.nombre}'>"

#aqui se genera la categoria por separado, como una columna pero en relacion a los libros