from sqlalchemy import Column, BigInteger, String, Text, DateTime, Integer, ForeignKey, Identity, func
from sqlalchemy.orm import relationship
from app.database import Base


class Persona(Base):
    __tablename__ = "personas"

    id = Column(BigInteger, Identity(always=True), primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    persona_type = Column(String(50), server_default="fictional_ai")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    traits = relationship("PersonalityTrait", back_populates="persona", cascade="all, delete-orphan")
    interests = relationship("Interest", back_populates="persona", cascade="all, delete-orphan")
    communication_styles = relationship("CommunicationStyle", back_populates="persona", cascade="all, delete-orphan")
    memories = relationship("Memory", back_populates="persona", cascade="all, delete-orphan")
    interaction_rules = relationship("InteractionRule", back_populates="persona", cascade="all, delete-orphan")


class PersonalityTrait(Base):
    __tablename__ = "personality_traits"

    id = Column(BigInteger, Identity(always=True), primary_key=True)
    persona_id = Column(BigInteger, ForeignKey("personas.id", ondelete="CASCADE"), nullable=False)
    trait_name = Column(String(150), nullable=False)
    trait_description = Column(Text, nullable=True)
    source_type = Column(String(30), nullable=False, server_default="impression")
    confidence = Column(String(20), nullable=False, server_default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    persona = relationship("Persona", back_populates="traits")


class Interest(Base):
    __tablename__ = "interests"

    id = Column(BigInteger, Identity(always=True), primary_key=True)
    persona_id = Column(BigInteger, ForeignKey("personas.id", ondelete="CASCADE"), nullable=False)
    interest_name = Column(String(150), nullable=False)
    category = Column(String(80), nullable=True)
    description = Column(Text, nullable=True)
    source_type = Column(String(30), nullable=False, server_default="impression")
    confidence = Column(String(20), nullable=False, server_default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    persona = relationship("Persona", back_populates="interests")


class CommunicationStyle(Base):
    __tablename__ = "communication_style"

    id = Column(BigInteger, Identity(always=True), primary_key=True)
    persona_id = Column(BigInteger, ForeignKey("personas.id", ondelete="CASCADE"), nullable=False)
    expression = Column(String(150), nullable=False)
    meaning = Column(Text, nullable=True)
    usage_context = Column(Text, nullable=True)
    style_type = Column(String(50), nullable=True)
    source_type = Column(String(30), nullable=False, server_default="direct_observation")
    confidence = Column(String(20), nullable=False, server_default="high")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    persona = relationship("Persona", back_populates="communication_styles")


class Memory(Base):
    __tablename__ = "memories"

    id = Column(BigInteger, Identity(always=True), primary_key=True)
    persona_id = Column(BigInteger, ForeignKey("personas.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    memory_type = Column(String(50), nullable=True)
    source_type = Column(String(30), nullable=False, server_default="impression")
    confidence = Column(String(20), nullable=False, server_default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    persona = relationship("Persona", back_populates="memories")


class InteractionRule(Base):
    __tablename__ = "interaction_rules"

    id = Column(BigInteger, Identity(always=True), primary_key=True)
    persona_id = Column(BigInteger, ForeignKey("personas.id", ondelete="CASCADE"), nullable=False)
    rule_name = Column(String(150), nullable=False)
    rule_description = Column(Text, nullable=False)
    priority = Column(Integer, nullable=True, server_default="1")
    source_type = Column(String(30), nullable=False, server_default="impression")
    confidence = Column(String(20), nullable=False, server_default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    persona = relationship("Persona", back_populates="interaction_rules")


if __name__ == "__main__":
    from app.database import SessionLocal

    session = SessionLocal()
    persona = session.query(Persona).first()
    if persona:
        print("Name:", persona.name)
        print("traits:", len(persona.traits))
        print("interests:", len(persona.interests))
        print("communication_styles:", len(persona.communication_styles))
        print("memories:", len(persona.memories))
        print("interaction_rules:", len(persona.interaction_rules))
    else:
        print("No persona found")
    session.close()