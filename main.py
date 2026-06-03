import re

# -------------------------
# FILE READING
# -------------------------

def read_file(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


# -------------------------
# PREPROCESSING
# -------------------------

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s.]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# -------------------------
# SENTENCE SPLITTING
# -------------------------

def split_sentences(text):
    return [s.strip() for s in text.split('.') if s.strip()]


# -------------------------
# NAIVE MATCHING
# -------------------------

def naive_match(sentences1, sentences2):
    matches = []

    for s1 in sentences1:
        if s1 in sentences2:
            matches.append(s1)

    return matches


# -------------------------
# KMP ALGORITHM
# -------------------------

def compute_lps(pattern):

    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]

            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):

    lps = compute_lps(pattern)

    i = 0
    j = 0

    while i < len(text):

        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == len(pattern):
            return True

        elif i < len(text) and pattern[j] != text[i]:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return False


# -------------------------
# RABIN KARP
# -------------------------

def rabin_karp(text, pattern):

    d = 256
    q = 101

    m = len(pattern)
    n = len(text)

    p = 0
    t = 0
    h = 1

    for i in range(m - 1):
        h = (h * d) % q

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):

        if p == t:
            if text[i:i+m] == pattern:
                return True

        if i < n - m:

            t = (d * (t - ord(text[i]) * h) +
                 ord(text[i + m])) % q

            if t < 0:
                t += q

    return False


# -------------------------
# SIMILARITY
# -------------------------

def similarity(matches, total):

    if total == 0:
        return 0

    return (len(matches) / total) * 100


# -------------------------
# REPORT
# -------------------------

def generate_report(matches, score):

    with open("reports/report.txt", "w",
              encoding="utf-8") as file:

        file.write("PLAGIARISM REPORT\n\n")
        file.write(f"Similarity : {score:.2f}%\n\n")

        file.write("Matched Content:\n")

        for m in matches:
            file.write("- " + m + "\n")


# -------------------------
# MAIN
# -------------------------

def main():

    original = read_file(
        "documents/original.txt")

    submitted = read_file(
        "documents/submitted.txt")

    original = clean_text(original)
    submitted = clean_text(submitted)

    original_sentences = split_sentences(original)
    submitted_sentences = split_sentences(submitted)

    matches = naive_match(
        original_sentences,
        submitted_sentences
    )

    score = similarity(
        matches,
        len(original_sentences)
    )

    print("\n=== PLAGIARISM REPORT ===")
    print(f"Similarity : {score:.2f}%")

    print("\nMatched Sentences:")

    for m in matches:
        print("-", m)

    generate_report(matches, score)

    print("\nReport Saved Successfully")


if __name__ == "__main__":
    main()