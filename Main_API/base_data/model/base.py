from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, declared_attr
from Main_API.config import settings

class Base(DeclarativeBase): # указываем моедль которая будет родителем у всех моделей
    __abstract__ = True # указываем что класс абстрактный

    @declared_attr.directive # Указываем что бы бралось имя класса для работы с таблицей базы данных 
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"

    id: Mapped[int] = mapped_column(primary_key=True) # указываем что у всех есть id 