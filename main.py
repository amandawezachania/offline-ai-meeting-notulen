# =============================================
# FILE : main.py
# FUNGSI :
# Whisper
# -> Speaker Diarization
# -> Alignment
# -> Format Dialog
# -> Gemma Summary
# -> Evaluation
# =============================================

import os

from whisper_model import transcribe_audio
from diarization import diarize_audio
from alignment import (
    align_transcript,
    save_alignment,
    format_dialog
)
from gemma_summary import summarize
from evaluation import evaluate
from der_evaluation import evaluate_der

# =============================================
# Folder Output
# =============================================

OUTPUT_FOLDER = "output"

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)

# =============================================
# Daftar Audio
# =============================================

audio_files = [

{
        "path": r"audio\Audio1.mp3",
        "num_speakers": None
    }


]

# =============================================
# PROSES
# =============================================

for audio in audio_files:

    path = audio["path"]
    jumlah = audio["num_speakers"]

    nama = os.path.splitext(
        os.path.basename(path)
    )[0]

    print("=" * 60)
    print(nama)
    print("=" * 60)

    # =============================================
    # 1. WHISPER
    # =============================================

    print("1. Whisper")

    whisper_result = transcribe_audio(path)

    print("   selesai")
    print(f"   Kata   : {whisper_result['word_count']}")
    print(f"   Waktu  : {whisper_result['process_time']} detik")

    # =============================================
    # 2. DIARIZATION
    # =============================================

    print()
    print("2. Speaker Diarization")

    speaker_result = diarize_audio(
        path,
        jumlah
    )

    print("   selesai")
    print(f"   Segmen : {len(speaker_result)}")

    # =============================================
    # 3. ALIGNMENT
    # =============================================

    print()
    print("3. Alignment")

    alignment_result = align_transcript(
        whisper_result["segments"],
        speaker_result
    )

    print("   selesai")

    # =============================================
    # 4. FORMAT DIALOG
    # =============================================

    print()
    print("4. Format Dialog")

    dialog = format_dialog(
        alignment_result
    )

    print("   selesai")

    # =============================================
    # 5. GEMMA SUMMARY
    # =============================================

    print()
    print("5. Membuat Notulensi")

    summary = summarize(dialog)

    print("   selesai")

    # =============================================
    # 6. EVALUATION
    # =============================================

    print()
    print("6. Evaluasi")

    reference_path = os.path.join(
        "reference",
        f"{nama}.txt"
    )

    if os.path.exists(reference_path):

        with open(
            reference_path,
            "r",
            encoding="utf-8"
        ) as f:

            reference = f.read()

        hasil_evaluasi = evaluate(
            reference,
            whisper_result["text"]
        )

    else:

        hasil_evaluasi = {

            "wer": "-",

            "rouge": {

                "precision": "-",
                "recall": "-",
                "f1": "-"

            },

            "bertscore": {

                "precision": "-",
                "recall": "-",
                "f1": "-"

            }

        }

    # =============================================
    # Evaluasi DER
    # =============================================

    reference_der = os.path.join(
        "reference_diarization",
        f"{nama}.txt"
    )

    if os.path.exists(reference_der):

        hasil_der = evaluate_der(
            reference_der,
            speaker_result
        )

    else:

        hasil_der = "-"

    print(f"   WER              : {hasil_evaluasi['wer']}")
    print(f"   DER              : {hasil_der}")

    print(f"   ROUGE-1 Precision: {hasil_evaluasi['rouge']['precision']}")
    print(f"   ROUGE-1 Recall   : {hasil_evaluasi['rouge']['recall']}")
    print(f"   ROUGE-1 F1       : {hasil_evaluasi['rouge']['f1']}")

    print(f"   BERT Precision   : {hasil_evaluasi['bertscore']['precision']}")
    print(f"   BERT Recall      : {hasil_evaluasi['bertscore']['recall']}")
    print(f"   BERT F1          : {hasil_evaluasi['bertscore']['f1']}")
    # =============================================
    # SAVE TRANSKRIP
    # =============================================

    with open(
        os.path.join(
            OUTPUT_FOLDER,
            f"{nama}_transkripsi.txt"
        ),
        "w",
        encoding="utf-8"
    ) as f:

        for seg in whisper_result["segments"]:

            f.write(
                f"[{seg['start']:.2f}-{seg['end']:.2f}] "
                f"{seg['text']}\n"
            )

    # =============================================
    # SAVE DIARIZATION
    # =============================================

    with open(
        os.path.join(
            OUTPUT_FOLDER,
            f"{nama}_diarization.txt"
        ),
        "w",
        encoding="utf-8"
    ) as f:

        for seg in speaker_result:

            f.write(
                f"[{seg['start']:.2f}-{seg['end']:.2f}] "
                f"{seg['speaker']}\n"
            )

    # =============================================
    # SAVE ALIGNMENT
    # =============================================

    save_alignment(

        alignment_result,

        os.path.join(

            OUTPUT_FOLDER,

            f"{nama}_alignment.txt"

        )

    )

    # =============================================
    # SAVE SUMMARY
    # =============================================

    with open(
        os.path.join(
            OUTPUT_FOLDER,
            f"{nama}_summary.txt"
        ),
        "w",
        encoding="utf-8"
    ) as f:

        f.write(summary)

    # =============================================
    # SAVE EVALUATION
    # =============================================

    with open(
        os.path.join(
            OUTPUT_FOLDER,
            f"{nama}_evaluation.txt"
        ),
        "w",
        encoding="utf-8"
    ) as f:

        f.write("===== HASIL EVALUASI =====\n\n")

        f.write(f"WER : {hasil_evaluasi['wer']}\n")
        f.write(f"DER : {hasil_der}\n\n")

        f.write("ROUGE-1\n")
        f.write(f"Precision : {hasil_evaluasi['rouge']['precision']}\n")
        f.write(f"Recall    : {hasil_evaluasi['rouge']['recall']}\n")
        f.write(f"F1-Score  : {hasil_evaluasi['rouge']['f1']}\n\n")

        f.write("BERTScore\n")
        f.write(f"Precision : {hasil_evaluasi['bertscore']['precision']}\n")
        f.write(f"Recall    : {hasil_evaluasi['bertscore']['recall']}\n")
        f.write(f"F1-Score  : {hasil_evaluasi['bertscore']['f1']}\n")

    print()
    print("Output berhasil disimpan.")