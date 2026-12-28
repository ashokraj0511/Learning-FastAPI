from sqlalchemy import Column, Integer, String, DateTime
from database import Base


class Customer(Base):

    __tablename__ = "Customers"

    customer_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=False
    )

    phone = Column(String(20))

    city = Column(String(100))

    created_at = Column(DateTime)