import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY غير موجود في ملف .env")

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client(api_key=API_KEY)


def get_gemini_reply(system_prompt: str, user_message: str, history: list[dict] | None = None) -> str:
    """
    history: قائمة اختيارية من {"role": "user"|"model", "text": "..."}
    """
    contents = []

    if history:
        for msg in history:
            contents.append(
                types.Content(
                    role=msg["role"],
                    parts=[types.Part(text=msg["text"])],
                )
            )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_message)],
        )
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.9,
        ),
    )

    return response.text or ""


if __name__ == "__main__":
    # اختبار سريع: تحميل الشخصية + بناء prompt + إرسال رسالة
    sys.stdout.reconfigure(encoding="utf-8")

    from app.database import SessionLocal
    from app.crud import get_persona_profile
    from app.prompt_builder import build_system_prompt

    db = SessionLocal()
    profile = get_persona_profile(db, 1)
    db.close()

    if not profile:
        print("Persona not found")
        raise SystemExit(1)

    system_prompt = build_system_prompt(profile)
    test_message = "مرحبا! عرفيني بنفسك باختصار."

    reply = get_gemini_reply(system_prompt, test_message)

    with open("ai_test_output.txt", "w", encoding="utf-8") as f:
        f.write("=== USER ===\n")
        f.write(test_message + "\n\n")
        f.write("=== ECHO ===\n")
        f.write(reply + "\n")

    print("Model:", MODEL_NAME)
    print("Reply length (chars):", len(reply))
    print("Saved to ai_test_output.txt")