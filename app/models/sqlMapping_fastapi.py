# file: to mapp to a specific schema+table

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Date, Numeric
    # Numeric = with decimals

class Base(DeclarativeBase):
    """
    - creating a base class that all your ORM models will inherit from
    - contains all tables/schemas
    - gives models the ability to map class attributes to DB columns
    i.e. Base.metadata contains all the models and their table structure
    e.x. sql create_all, flips through all models and build actual tables
    """
    pass

class Person(Base):
    __tablename__ = "person"
    __table_args__ = {"schema":"contact_book"}

    name: Mapped[String] = mapped_column(String, primary_key=True)
    phone: Mapped[String] = mapped_column(String(50)) # limits length of char
    gender: Mapped[String] = mapped_column(String)
    country: Mapped[String] = mapped_column(String)
