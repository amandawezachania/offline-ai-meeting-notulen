# =============================================
# FILE : alignment.py
# =============================================

SPEAKER_MAP = {}


def get_speaker_name(label):

    if label not in SPEAKER_MAP:

        SPEAKER_MAP[label] = f"Pembicara {len(SPEAKER_MAP)+1}"

    return SPEAKER_MAP[label]


def cari_speaker(segment_whisper, speaker_segments):

    start = segment_whisper["start"]
    end = segment_whisper["end"]

    overlap_terbesar = -1
    speaker = "Pembicara 1"

    for seg in speaker_segments:

        overlap = min(end, seg["end"]) - max(start, seg["start"])

        if overlap > overlap_terbesar:

            overlap_terbesar = overlap
            speaker = get_speaker_name(seg["speaker"])

    return speaker


def align_transcript(
    whisper_segments,
    speaker_segments
):

    hasil = []

    for seg in whisper_segments:

        hasil.append({

            "speaker": cari_speaker(seg, speaker_segments),

            "start": seg["start"],

            "end": seg["end"],

            "text": seg["text"]

        })

    return hasil


def format_dialog(alignment):

    dialog = ""

    current = None

    buffer = []

    for item in alignment:

        if current is None:

            current = item["speaker"]

        if item["speaker"] != current:

            dialog += current + ":\n"

            dialog += " ".join(buffer)

            dialog += "\n\n"

            current = item["speaker"]

            buffer = []

        buffer.append(item["text"])

    if buffer:

        dialog += current + ":\n"

        dialog += " ".join(buffer)

    return dialog


def save_alignment(alignment, output_path):

    with open(output_path, "w", encoding="utf-8") as f:

        for item in alignment:

            f.write(

                f"[{item['start']:.2f}-{item['end']:.2f}] "

                f"{item['speaker']} : "

                f"{item['text']}\n"

            )