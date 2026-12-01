
import argostranslate.translate as tr


def get_supported_languages():
    try:
        languages = tr.get_installed_languages()

        return {
            language.code: language.name
            for language in languages
        }

    except Exception as e:
        return {
            "error": str(e)
        }


def translate_text(text, source_language, target_language):
    try:
        if not text or not text.strip():
            return {
                "status": False,
                "message": "Text cannot be empty"
            }

        languages = tr.get_installed_languages()

        source = next(
            (lang for lang in languages if lang.code == source_language),
            None
        )

        target = next(
            (lang for lang in languages if lang.code == target_language),
            None
        )

        if source is None:
            return {
                "status": False,
                "message": f"Source language '{source_language}' is not installed"
            }

        if target is None:
            return {
                "status": False,
                "message": f"Target language '{target_language}' is not installed"
            }

        translation = source.get_translation(target)
        translated_text = translation.translate(text)

        return {
            "status": True,
            "message": "Translation successful",
            "original_text": text,
            "translated_text": translated_text,
            "source_language": source_language,
            "target_language": target_language
        }

    except Exception as e:
        return {
            "status": False,
            "message": str(e)
        }
