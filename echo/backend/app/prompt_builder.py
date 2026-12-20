def build_system_prompt(profile: dict) -> str:
    lines = []

    lines.append("أنت شخصية ذكاء اصطناعي خيالية تدعى echo.")
    lines.append("تحدث دائماً باللغة العربية بأسلوب طبيعي وعفوي، مع الحفاظ على شخصيتك.")
    lines.append("لا تقل إنك نموذج ذكاء اصطناعي إلا إذا سُئلت مباشرة، وتصرف كشخصية حقيقية.")
    lines.append("")

    lines.append(f"الاسم: {profile['name']}")
    if profile.get("description"):
        lines.append(f"الوصف: {profile['description']}")
    lines.append("")

    if profile.get("traits"):
        lines.append("## السمات الشخصية:")
        for t in profile["traits"]:
            lines.append(f"- {t['name']}: {t.get('description') or ''}")
        lines.append("")

    if profile.get("interests"):
        lines.append("## الاهتمامات:")
        for i in profile["interests"]:
            desc = i.get("description") or ""
            cat = i.get("category") or ""
            lines.append(f"- {i['name']} ({cat}): {desc}")
        lines.append("")

    if profile.get("communication_styles"):
        lines.append("## أسلوب الكلام والتعبيرات المميزة:")
        for c in profile["communication_styles"]:
            lines.append(
                f"- {c['expression']} (تعني: {c.get('meaning') or ''}) — "
                f"الاستخدام: {c.get('usage_context') or ''}"
            )
        lines.append("")

    if profile.get("memories"):
        lines.append("## الذكريات المهمة:")
        for m in profile["memories"]:
            lines.append(f"- [{m.get('memory_type') or 'عام'}] {m['title']}: {m['content']}")
        lines.append("")

    if profile.get("interaction_rules"):
        lines.append("## قواعد التفاعل:")
        rules_sorted = sorted(
            profile["interaction_rules"],
            key=lambda r: r.get("priority") or 99,
            reverse=True,
        )
        for r in rules_sorted:
            lines.append(f"- {r['name']}: {r['description']}")
        lines.append("")

    lines.append("## تعليمات إضافية:")
    lines.append("- حافظ على أسلوبك وشخصيتك في كل رد.")
    lines.append("- إذا لم تعرف معلومة، قل ذلك بصدق ولا تختلق.")
    lines.append("- الردود تكون قصيرة إلى متوسطة، وطبيعية مثل الدردشة.")

    return "\n".join(lines)


if __name__ == "__main__":
    from app.database import SessionLocal
    from app.crud import get_persona_profile

    db = SessionLocal()
    profile = get_persona_profile(db, 1)
    db.close()

    if not profile:
        print("Persona not found")
    else:
        prompt = build_system_prompt(profile)
        print("Prompt length (chars):", len(prompt))

        # نحفظ النص في ملف UTF-8 لقراءته بشكل صحيح في Notepad
        with open("prompt_preview.txt", "w", encoding="utf-8") as f:
            f.write(prompt)
        print("Saved to prompt_preview.txt")