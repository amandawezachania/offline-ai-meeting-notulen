# =============================================
# der_evaluation.py
# Evaluasi Speaker Diarization (DER)
# =============================================

import re

from pyannote.core import Annotation, Segment
from pyannote.metrics.diarization import DiarizationErrorRate


# =============================================
# Membaca Ground Truth
# Mendukung dua format:
#
# [0.03-4.40] SPEAKER_01
#
# atau
#
# 0.03 4.40 SPEAKER_01
# =============================================

def load_reference(file_path):

    annotation = Annotation()

    with open(file_path, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            # Format:
            # [0.03-4.40] SPEAKER_01

            if line.startswith("["):

                match = re.match(
                    r"\[(.*?)\-(.*?)\]\s+(.*)",
                    line
                )

                if match is None:
                    continue

                start = float(match.group(1))
                end = float(match.group(2))
                speaker = match.group(3)

            # Format:
            # 0.03 4.40 SPEAKER_01

            else:

                parts = line.split()

                if len(parts) != 3:
                    continue

                start = float(parts[0])
                end = float(parts[1])
                speaker = parts[2]

            annotation[
                Segment(start, end)
            ] = speaker

    return annotation


# =============================================
# Hasil Prediksi
# =============================================

def prediction_to_annotation(prediction):

    annotation = Annotation()

    for seg in prediction:

        annotation[
            Segment(
                float(seg["start"]),
                float(seg["end"])
            )
        ] = seg["speaker"]

    return annotation


# =============================================
# Hitung DER
# =============================================

def evaluate_der(reference_file, prediction):

    metric = DiarizationErrorRate()

    reference = load_reference(reference_file)

    hypothesis = prediction_to_annotation(prediction)

    der = metric(
        reference,
        hypothesis
    )

    return round(float(der), 4)# =============================================
# der_evaluation.py
# Evaluasi Speaker Diarization (DER)
# =============================================

import re

from pyannote.core import Annotation, Segment
from pyannote.metrics.diarization import DiarizationErrorRate


# =============================================
# Membaca Ground Truth
# Mendukung dua format:
#
# [0.03-4.40] SPEAKER_01
#
# atau
#
# 0.03 4.40 SPEAKER_01
# =============================================

def load_reference(file_path):

    annotation = Annotation()

    with open(file_path, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            # Format:
            # [0.03-4.40] SPEAKER_01

            if line.startswith("["):

                match = re.match(
                    r"\[(.*?)\-(.*?)\]\s+(.*)",
                    line
                )

                if match is None:
                    continue

                start = float(match.group(1))
                end = float(match.group(2))
                speaker = match.group(3)

            # Format:
            # 0.03 4.40 SPEAKER_01

            else:

                parts = line.split()

                if len(parts) != 3:
                    continue

                start = float(parts[0])
                end = float(parts[1])
                speaker = parts[2]

            annotation[
                Segment(start, end)
            ] = speaker

    return annotation


# =============================================
# Hasil Prediksi
# =============================================

def prediction_to_annotation(prediction):

    annotation = Annotation()

    for seg in prediction:

        annotation[
            Segment(
                float(seg["start"]),
                float(seg["end"])
            )
        ] = seg["speaker"]

    return annotation


# =============================================
# Hitung DER
# =============================================

def evaluate_der(reference_file, prediction):

    metric = DiarizationErrorRate()

    reference = load_reference(reference_file)

    hypothesis = prediction_to_annotation(prediction)

    der = metric(
        reference,
        hypothesis
    )

    return round(float(der), 4)# =============================================
# der_evaluation.py
# Evaluasi Speaker Diarization (DER)
# =============================================

import re

from pyannote.core import Annotation, Segment
from pyannote.metrics.diarization import DiarizationErrorRate


# =============================================
# Membaca Ground Truth
# Mendukung dua format:
#
# [0.03-4.40] SPEAKER_01
#
# atau
#
# 0.03 4.40 SPEAKER_01
# =============================================

def load_reference(file_path):

    annotation = Annotation()

    with open(file_path, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            # Format:
            # [0.03-4.40] SPEAKER_01

            if line.startswith("["):

                match = re.match(
                    r"\[(.*?)\-(.*?)\]\s+(.*)",
                    line
                )

                if match is None:
                    continue

                start = float(match.group(1))
                end = float(match.group(2))
                speaker = match.group(3)

            # Format:
            # 0.03 4.40 SPEAKER_01

            else:

                parts = line.split()

                if len(parts) != 3:
                    continue

                start = float(parts[0])
                end = float(parts[1])
                speaker = parts[2]

            annotation[
                Segment(start, end)
            ] = speaker

    return annotation


# =============================================
# Hasil Prediksi
# =============================================

def prediction_to_annotation(prediction):

    annotation = Annotation()

    for seg in prediction:

        annotation[
            Segment(
                float(seg["start"]),
                float(seg["end"])
            )
        ] = seg["speaker"]

    return annotation


# =============================================
# Hitung DER
# =============================================

def evaluate_der(reference_file, prediction):

    metric = DiarizationErrorRate()

    reference = load_reference(reference_file)

    hypothesis = prediction_to_annotation(prediction)

    der = metric(
        reference,
        hypothesis
    )

    return round(float(der), 4)