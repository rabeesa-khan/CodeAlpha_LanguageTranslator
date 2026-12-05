
import html
import requests

API_URL = "https://api.mymemory.translated.net/get"


def translate_text(text, source_language, target_language):
    """Translate text using the MyMemory REST API."""

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Please enter some text.")

    if source_language == target_language:
        raise ValueError("Please select two different languages.")

    params = {
        "q": text.strip(),
        "langpair": f"{source_language}|{target_language}"
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        try:
            data = response.json()
        except ValueError:
            raise RuntimeError("The translation service returned an invalid response.")

        status = data.get("responseStatus")

        if str(status) != "200":
            details = data.get("responseDetails")
            raise RuntimeError(details or "Translation failed. Please try again.")

        if data.get("quotaFinished"):
            raise RuntimeError(
                "The daily translation quota has been reached. Please try again later."
            )

        response_data = data.get("responseData") or {}
        translated_text = response_data.get("translatedText")

        if not translated_text:
            raise RuntimeError("No translation was returned by the API.")

        # Convert HTML entities into normal characters.
        translated_text = html.unescape(translated_text).strip()

        if not translated_text:
            raise RuntimeError("The returned translation is empty.")

        return translated_text

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "The translation request timed out. Please try again."
        )

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            f"Translation service error: {error}"
        )

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Could not connect to MyMemory. Please check your internet connection."
        )

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Network error: {error}"
        )
