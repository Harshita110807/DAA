import random

# ---------------- Naive Pattern Search ----------------
def simple_search(txt, pat):
    txt_len = len(txt)
    pat_len = len(pat)

    positions = []
    comp = 0

    for start in range(txt_len - pat_len + 1):
        found = True

        for idx in range(pat_len):
            comp += 1
            if txt[start + idx] != pat[idx]:
                found = False
                break

        if found:
            positions.append(start)

    return positions, comp


# ---------------- Compute LPS Array ----------------
def build_lps(pat):
    size = len(pat)
    lps = [0] * size

    prefix = 0
    i = 1

    while i < size:
        if pat[i] == pat[prefix]:
            prefix += 1
            lps[i] = prefix
            i += 1
        else:
            if prefix != 0:
                prefix = lps[prefix - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


# ---------------- KMP Search ----------------
def kmp_pattern_search(txt, pat):
    lps = build_lps(pat)

    txt_ptr = 0
    pat_ptr = 0

    matches = []
    comp = 0

    while txt_ptr < len(txt):
        comp += 1

        if txt[txt_ptr] == pat[pat_ptr]:
            txt_ptr += 1
            pat_ptr += 1

        if pat_ptr == len(pat):
            matches.append(txt_ptr - pat_ptr)
            pat_ptr = lps[pat_ptr - 1]

        elif txt_ptr < len(txt) and txt[txt_ptr] != pat[pat_ptr]:
            if pat_ptr != 0:
                pat_ptr = lps[pat_ptr - 1]
            else:
                txt_ptr += 1

    return matches, comp


# ---------------- Rabin-Karp Search ----------------
def rk_search(txt, pat):
    base = 256
    prime = 101

    n = len(txt)
    m = len(pat)

    pattern_hash = 0
    text_hash = 0
    highest = pow(base, m - 1, prime)

    result = []
    comp = 0

    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(pat[i])) % prime
        text_hash = (base * text_hash + ord(txt[i])) % prime

    for window in range(n - m + 1):

        if pattern_hash == text_hash:
            matched = True

            for j in range(m):
                comp += 1
                if txt[window + j] != pat[j]:
                    matched = False
                    break

            if matched:
                result.append(window)

        if window < n - m:
            text_hash = (
                base * (text_hash - ord(txt[window]) * highest)
                + ord(txt[window + m])
            ) % prime

            if text_hash < 0:
                text_hash += prime

    return result, comp


# ---------------- Main Program ----------------
text = "AABAACAADAABAABA"
pattern = "AABA"

print(f"Text:    {text}")
print(f"Pattern: {pattern}")

naive_match, naive_comp = simple_search(text, pattern)
kmp_match, kmp_comp = kmp_pattern_search(text, pattern)
rk_match, rk_comp = rk_search(text, pattern)

print(f"\nNaive  -> Matches at: {naive_match}, Comparisons: {naive_comp}")
print(f"KMP    -> Matches at: {kmp_match}, Comparisons: {kmp_comp}")
print(f"RK     -> Matches at: {rk_match}, Comparisons: {rk_comp}")

# ---------------- Performance Comparison ----------------
large_text = "".join(random.choice("ABCD") for _ in range(10000))

pattern_list = [
    "AB",
    "ABCD",
    "ABCDAB",
    "ABCDABCD"
]

print(f'\n{"Pattern":>12} {"Naive":>10} {"KMP":>10} {"RK":>10}')
print("-" * 50)

for pat in pattern_list:
    _, n_comp = simple_search(large_text, pat)
    _, k_comp = kmp_pattern_search(large_text, pat)
    _, r_comp = rk_search(large_text, pat)

    print(f"{pat:>12} {n_comp:>10} {k_comp:>10} {r_comp:>10}")