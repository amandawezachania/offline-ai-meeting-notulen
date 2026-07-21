import requests


MODEL_NAME = "gemma3:4b"


PROMPT = """
Anda adalah AI pembuat notulensi rapat.

Buat hasil dengan format berikut.

# Ringkasan

# Poin Pembahasan

# Keputusan

# Tindak Lanjut

# Kesimpulan

Gunakan Bahasa Indonesia formal.

Jangan menambahkan informasi yang tidak terdapat pada percakapan.

Jika tidak ditemukan keputusan atau tindak lanjut, tuliskan "Tidak ditemukan."

Percakapan:

{}
"""

def summarize(text):

    prompt = PROMPT.format(text)

    response = requests.post(

        "http://localhost:11434/api/generate",

        json={

            "model": MODEL_NAME,

            "prompt": prompt,

            "stream": False

        }

    )

    return response.json()["response"]