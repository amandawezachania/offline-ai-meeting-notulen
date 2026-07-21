# =============================================
# FILE : diarization.py
# FUNGSI : Speaker Diarization
# MODEL : pyannote/speaker-diarization-3.1
# =============================================

import os
import tempfile
import subprocess
import soundfile as sf
import torch

from pyannote.audio import Pipeline

print("Memuat model Speaker Diarization...")

pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization-3.1",
)

print("Model Speaker Diarization berhasil dimuat!\n")


def convert_to_wav(audio_path):

    temp = tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    )

    wav_path = temp.name
    temp.close()

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            audio_path,
            "-ar",
            "16000",
            "-ac",
            "1",
            wav_path
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True
    )

    return wav_path


def load_audio(wav_path):

    audio, sample_rate = sf.read(
        wav_path,
        dtype="float32"
    )

    if audio.ndim == 1:
        waveform = torch.tensor(audio).unsqueeze(0)
    else:
        waveform = torch.tensor(audio.T)

    return {
        "waveform": waveform,
        "sample_rate": sample_rate
    }


def diarize_audio(audio_path, num_speakers=None):
    """
    Melakukan Speaker Diarization.

    Parameters
    ----------
    audio_path : str
    num_speakers : int | None

    Returns
    -------
    list
    """

    wav_path = convert_to_wav(audio_path)

    try:

        audio = load_audio(wav_path)

        if num_speakers is None:
            diarization = pipeline(audio)
        else:
            diarization = pipeline(
                audio,
                num_speakers=num_speakers
            )

        annotation = diarization.speaker_diarization

        segments = []

        for segment, _, speaker in annotation.itertracks(yield_label=True):

            # Ubah SPEAKER_00 -> SPEAKER_01
            speaker_number = int(speaker.split("_")[1]) + 1
            speaker_label = f"SPEAKER_{speaker_number:02d}"

            segments.append({
                "start": round(segment.start, 2),
                "end": round(segment.end, 2),
                "speaker": speaker_label
            })

        return segments

    finally:

        if os.path.exists(wav_path):
            os.remove(wav_path)