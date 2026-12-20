from sqlalchemy.orm import Session
from app.models import Persona


def get_persona_profile(db: Session, persona_id: int) -> dict | None:
    persona = db.query(Persona).filter(Persona.id == persona_id).first()
    if not persona:
        return None

    return {
        "id": persona.id,
        "name": persona.name,
        "description": persona.description,
        "persona_type": persona.persona_type,
        "traits": [
            {
                "name": t.trait_name,
                "description": t.trait_description,
                "confidence": t.confidence,
            }
            for t in persona.traits
        ],
        "interests": [
            {
                "name": i.interest_name,
                "category": i.category,
                "description": i.description,
            }
            for i in persona.interests
        ],
        "communication_styles": [
            {
                "expression": c.expression,
                "meaning": c.meaning,
                "usage_context": c.usage_context,
                "style_type": c.style_type,
            }
            for c in persona.communication_styles
        ],
        "memories": [
            {
                "title": m.title,
                "content": m.content,
                "memory_type": m.memory_type,
                "confidence": m.confidence,
            }
            for m in persona.memories
        ],
        "interaction_rules": [
            {
                "name": r.rule_name,
                "description": r.rule_description,
                "priority": r.priority,
            }
            for r in persona.interaction_rules
        ],
    }


if __name__ == "__main__":
    from app.database import SessionLocal

    db = SessionLocal()
    profile = get_persona_profile(db, 1)
    if profile:
        print("Name:", profile["name"])
        print("traits:", len(profile["traits"]))
        print("interests:", len(profile["interests"]))
        print("styles:", len(profile["communication_styles"]))
        print("memories:", len(profile["memories"]))
        print("rules:", len(profile["interaction_rules"]))
    else:
        print("Persona not found")
    db.close()