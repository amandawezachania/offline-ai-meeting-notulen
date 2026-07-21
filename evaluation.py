# =============================================
# evaluation.py
# Evaluasi WER, ROUGE-1, dan BERTScore
# =============================================

from bert_score import score


def levenshtein(ref, hyp):

    m = len(ref)
    n = len(hyp)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i

    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):

        for j in range(1, n + 1):

            if ref[i - 1] == hyp[j - 1]:
                cost = 0
            else:
                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )

    return dp[m][n]


# =============================================
# WER
# =============================================

def word_error_rate(reference, hypothesis):

    ref = reference.split()
    hyp = hypothesis.split()

    if len(ref) == 0:
        return 0.0

    distance = levenshtein(ref, hyp)

    return distance / len(ref)


# =============================================
# ROUGE-1
# =============================================

def rouge1(reference, hypothesis):

    ref = reference.split()
    hyp = hypothesis.split()

    if len(ref) == 0 or len(hyp) == 0:

        return {
            "precision": 0,
            "recall": 0,
            "f1": 0
        }

    overlap = 0

    ref_copy = ref.copy()

    for word in hyp:

        if word in ref_copy:

            overlap += 1
            ref_copy.remove(word)

    precision = overlap / len(hyp)
    recall = overlap / len(ref)

    if precision + recall == 0:
        f1 = 0
    else:
        f1 = 2 * precision * recall / (precision + recall)

    return {

        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4)

    }


# =============================================
# BERTScore
# =============================================

def bertscore(reference, hypothesis):

    if reference.strip() == "" or hypothesis.strip() == "":

        return {
            "precision": 0,
            "recall": 0,
            "f1": 0
        }

    P, R, F1 = score(

        [hypothesis],
        [reference],

        lang="id",

        rescale_with_baseline=False

    )

    return {

        "precision": round(P.mean().item(), 4),
        "recall": round(R.mean().item(), 4),
        "f1": round(F1.mean().item(), 4)

    }


# =============================================
# Evaluasi Lengkap
# =============================================

def evaluate(reference, hypothesis):

    hasil = {

        "wer": round(
            word_error_rate(reference, hypothesis),
            4
        ),

        "rouge": rouge1(
            reference,
            hypothesis
        ),

        "bertscore": bertscore(
            reference,
            hypothesis
        )

    }

    return hasil