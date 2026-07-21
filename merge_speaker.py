# =============================================
# FILE : merge_speaker.py
# FUNGSI : Menggabungkan kalimat yang berasal
#          dari speaker yang sama
# =============================================

def merge_speaker_dialog(alignment_result):

    if len(alignment_result) == 0:
        return []

    hasil = []

    current = {
        "speaker": alignment_result[0]["speaker"],
        "start": alignment_result[0]["start"],
        "end": alignment_result[0]["end"],
        "text": alignment_result[0]["text"]
    }

    for item in alignment_result[1:]:

        if item["speaker"] == current["speaker"]:

            current["end"] = item["end"]
            current["text"] += " " + item["text"]

        else:

            hasil.append(current)

            current = {
                "speaker": item["speaker"],
                "start": item["start"],
                "end": item["end"],
                "text": item["text"]
            }

    hasil.append(current)

    return hasil