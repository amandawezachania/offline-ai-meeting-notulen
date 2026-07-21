# =============================================
# FILE : whisper_model.py
# FUNGSI : Speech-to-Text menggunakan Whisper
# MODEL : Whisper Base
# =============================================

import time
import whisper

print("Memuat model Whisper Base...")

model = whisper.load_model("base")

print("Model Whisper berhasil dimuat!\n")


def transcribe_audio(audio_path):
    """
    Mengubah audio menjadi teks beserta timestamp.

    Parameters
    ----------
    audio_path : str

    Returns
    -------
    dict
        {
            "segments": [...],
            "text": "...",
            "word_count": ...,
            "process_time": ...
        }
    """

    start = time.time()

    result = model.transcribe(
        audio_path,
        fp16=False,
        language="id"
    )

    process_time = time.time() - start

    full_text = ""

    segments = []

    for seg in result["segments"]:

        text = seg["text"].strip()

        full_text += text + " "

        segments.append({

            "start": round(seg["start"],2),

            "end": round(seg["end"],2),

            "text": text

        })

    return {

        "segments": segments,

        "text": full_text.strip(),

        "word_count": len(full_text.split()),

        "process_time": round(process_time,2)

    }