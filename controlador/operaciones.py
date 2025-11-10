from typing import Iterable , Optional
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select , update, delete
from modelo.libro import Libro, SessionLocal
from modelo.categoria import Categoria

def agregar(titulo: str, autor: str, precio: float, categoria_id: int) -> None:
# Crea un libro y confirma la transacci ón."""
    session = SessionLocal()
    try:
        nuevo = Libro(titulo = titulo, autor = autor, precio = precio, categoria_id = categoria_id)
        session.add(nuevo)
        session.commit() # Si algo falla , se capturará y se hara rollback
        print (f"Agregado: {nuevo}")
    except SQLAlchemyError as e:
        session.rollback()
        print("Error al agregar. Transacción revertida.")
        print("Detalle :", e)
    finally :
        session.close()


def listar() -> Iterable[Libro]:
#""" Retorna todos los libros ordenados por id."""
    session = SessionLocal()
    try:
        stmt = select(Libro).order_by(Libro.id.asc())
        return session.scalars(stmt).all()
    finally :
        session.close()

def buscar_por_autor(autor: str ) -> Iterable[Libro]:
#""" Filtra libros por autor exacto ."""
    session = SessionLocal()
    try:
        stmt = select(Libro).where(Libro.autor == autor).order_by (Libro.titulo.asc())   
        return session.scalars(stmt).all()
    finally :
        session.close()

def actualizar_precio(titulo : str , nuevo_precio : float ) -> bool :
#"""
#Actualiza el precio del primer libro con ese tí tulo .
#Página 11
#Guía Académica 14: SQLAlchemy (ORM) y concurrencia
#Retorna True si se actualiz ó alg ún registro .
#"""
    session = SessionLocal()
    try:
        stmt = (update(Libro).where(Libro.titulo == titulo).values(precio = nuevo_precio))
        result = session.execute(stmt)
        session.commit()
        return result.rowcount > 0
    except SQLAlchemyError as e:
        session.rollback()
        print ("Error en actualización. Transacción revertida.")
        print ("Detalle: ", e)
        return False
    finally :
        session.close()

def eliminar_por_titulo(titulo: str ) -> int:
    """ Elimina libros por tí tulo . Retorna la cantidad eliminada ."""
    session = SessionLocal()
    try:
        stmt = delete(Libro).where(Libro.titulo == titulo)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount or 0
    except SQLAlchemyError as e:
        session.rollback()
        print ("Error en eliminación. Transacción revertida.")
        print ("Detalle :", e )
        return 0
    finally :
        session.close()

def agregar_categoria(nombre: str):
    session = SessionLocal()
    try:
        c = Categoria(nombre=nombre)
        session.add(c)
        session.commit()
        print("Categoría agregada:", c)
    except SQLAlchemyError:
        session.rollback()
        print("Error al agregar categoría.")
    finally:
        session.close()

def buscar_categoria(nombre_cat: str):
    session = SessionLocal()
    try:
        categoria = session.query(Categoria).filter_by(nombre=nombre_cat).first()
        stmt = select(Libro).where(Libro.categoria_id == categoria.id)
        return session.scalars(stmt).all()
    except Exception as e:
        print("ERROR:", e)
        session.rollback()
        return []
    finally:
        session.close()        

def obtener_categoria(nombre: str):
    session = SessionLocal()
    try:
        return session.query(Categoria).filter_by(nombre=nombre).first()
    finally:
        session.close()
