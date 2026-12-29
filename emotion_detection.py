"""Emotion detection using the Watson NLP EmotionPredict service."""
import requests

URL = ('https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/'
       'NlpService/EmotionPredict')
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
EMOTIONS = ('anger', 'disgust', 'fear', 'joy', 'sadness')


def _empty_result():
    """Return a dictionary with None for every emotion and no dominant emotion."""
    return {'anger': None, 'disgust': None, 'fear': None, 'joy': None,
            'sadness': None, 'dominant_emotion': None}


def emotion_detector(text_to_analyze):
    """Analyse text and return scores plus the dominant emotion.

    Blank input or an HTTP 400 response yields a dictionary whose values are
    all None.
    """
    if not text_to_analyze or not text_to_analyze.strip():
        return _empty_result()
    try:
        response = requests.post(
            URL,
            json={"raw_document": {"text": text_to_analyze}},
            headers=HEADERS,
            timeout=10,
        )
    except requests.exceptions.RequestException:
        return _empty_result()
    if response.status_code == 400:
        # The service rejects the request (e.g. empty text): return a safe empty result.
        return _empty_result()
    if response.status_code != 200:
        return _empty_result()
    output = response.json()
    emotion = output['emotion']
    result = {name: emotion[name] for name in EMOTIONS}
    result['dominant_emotion'] = max(EMOTIONS, key=lambda name: emotion[name])
    return result
