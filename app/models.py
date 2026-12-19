from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(255), unique=True, nullable=False)

    password_hash = Column(String(255), nullable=False)

    role = Column(String(20), default="developer", nullable=False)

    created_at = Column(DateTime, server_default=func.now())

    incidents = relationship("Incident", back_populates="user")


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    title = Column(String(200), nullable=False)

    description = Column(Text, nullable=False)

    error_log = Column(Text, nullable=True)

    category = Column(String(100), default="Unclassified")

    severity = Column(String(20), default="Medium")

    status = Column(String(20), default="Open")

    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="incidents")

    solutions = relationship(
        "Solution", back_populates="incident", cascade="all, delete-orphan"
    )


class Solution(Base):
    __tablename__ = "solutions"

    id = Column(Integer, primary_key=True, index=True)

    incident_id = Column(Integer, ForeignKey("incidents.id"), nullable=False)

    suggestion = Column(Text, nullable=False)

    source = Column(String(50), default="rule_based")

    created_at = Column(DateTime, server_default=func.now())

    incident = relationship("Incident", back_populates="solutions")
