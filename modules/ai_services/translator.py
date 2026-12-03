"""EDUVORIQ text translation using Argos Translate.

Language models are installed on demand. Importing this module does not require
Argos Translate to be present, so unrelated EDUVORIQ menus can still start.
"""

from functools import lru_cache


def _argos_modules():
    try:
        import argostranslate.package as package
        import argostranslate.translate as translate
        return package, translate, None
    except ImportError as error:
        return None, None, (
            "Argos Translate is not installed. Run: "
            "python -m pip install argostranslate"
        )


def _language_catalog():
    package, translate, error = _argos_modules()
    if error:
        return [], error
    if package is None or translate is None:
        return [], "Argos Translate modules could not be loaded."

    try:
        installed = translate.get_installed_languages()
    except Exception as exc:
        return [], f"Could not read installed translation languages: {exc}"

    # Installed languages are preferred; available package metadata fills gaps.
    catalog = {lang.code: lang.name for lang in installed}
    try:
        for item in package.get_available_packages():
            catalog.setdefault(item.from_code, item.from_name)
            catalog.setdefault(item.to_code, item.to_name)
    except Exception:
        # An offline catalog is still useful when the package index is unreachable.
        pass

    return sorted(catalog.items()), None


def get_supported_languages():
    """Return language codes and names available locally or in the Argos catalog."""
    languages, error = _language_catalog()
    if error:
        return {"status": False, "message": error, "languages": {}}
    return {code: name for code, name in languages}


def _install_translation(source_code, target_code):
    package, translate, error = _argos_modules()
    if error:
        raise RuntimeError(error)
    if package is None or translate is None:
        raise RuntimeError("Argos Translate modules could not be loaded.")

    installed = translate.get_installed_languages()
    source = next((lang for lang in installed if lang.code == source_code), None)
    target = next((lang for lang in installed if lang.code == target_code), None)

    if source and target:
        existing = source.get_translation(target)
        if existing:
            return existing

    try:
        packages = package.get_available_packages()
        match = next(
            (item for item in packages
             if item.from_code == source_code and item.to_code == target_code),
            None
        )
        if match is None:
            raise RuntimeError(
                f"No Argos translation package is available for "
                f"{source_code} to {target_code}."
            )

        package_path = match.download()
        package.install_from_path(package_path)
        installed = translate.get_installed_languages()
        source = next((lang for lang in installed if lang.code == source_code), None)
        target = next((lang for lang in installed if lang.code == target_code), None)

        if source is None or target is None:
            raise RuntimeError("The translation package installed, but its languages could not be loaded.")

        translation = source.get_translation(target)
        if translation is None:
            raise RuntimeError("The installed package does not provide this translation direction.")
        return translation
    except Exception as exc:
        raise RuntimeError(
            f"Could not prepare {source_code} → {target_code} translation: {exc}"
        ) from exc


@lru_cache(maxsize=32)
def _get_translation(source_code, target_code):
    return _install_translation(source_code, target_code)


def translate_text(text, source_language, target_language):
    """Translate text with an installed or automatically downloaded Argos model."""
    if not isinstance(text, str) or not text.strip():
        return {"status": False, "message": "Text cannot be empty"}

    if not isinstance(source_language, str) or not source_language.strip():
        return {"status": False, "message": "Select a valid source language"}

    if not isinstance(target_language, str) or not target_language.strip():
        return {"status": False, "message": "Select a valid target language"}

    source_code = source_language.strip().lower()
    target_code = target_language.strip().lower()

    if source_code == target_code:
        return {
            "status": True,
            "message": "Source and target languages are the same",
            "original_text": text,
            "translated_text": text,
            "source_language": source_code,
            "target_language": target_code,
        }

    try:
        translation = _get_translation(source_code, target_code)
        translated_text = translation.translate(text.strip())
        if not isinstance(translated_text, str) or not translated_text.strip():
            raise RuntimeError("The translation engine returned an empty result.")

        return {
            "status": True,
            "message": "Translation successful",
            "original_text": text,
            "translated_text": translated_text,
            "source_language": source_code,
            "target_language": target_code,
        }
    except Exception as exc:
        return {"status": False, "message": str(exc)}
