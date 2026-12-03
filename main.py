"""Password Security Analysis Lab - local educational demonstration.
Uses invented sample passwords only. Offline. No real accounts or credentials."""
import csv
import hashlib
import re

LINE = "=" * 62


def load_samples(path="sample_data.txt"):
    samples = {}
    with open(path, encoding="utf-8") as f:
        for row in f:
            row = row.strip()
            if row and not row.startswith("#"):
                name, pwd = row.split(",", 1)
                samples[name] = pwd
    return samples


def strength(pwd):
    score = 0
    score += len(pwd) >= 12
    score += bool(re.search(r"[a-z]", pwd)) and bool(re.search(r"[A-Z]", pwd))
    score += bool(re.search(r"\d", pwd))
    score += bool(re.search(r"[^A-Za-z0-9]", pwd))
    if re.search(r"(welcome|password|qwerty|admin|123)", pwd, re.I):
        score -= 2
    return "Strong" if score >= 4 else "Medium" if score >= 3 else "Weak"


def sha256(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()


def bounded_match(verifier, candidates):
    return any(sha256(c) == verifier for c in candidates)


def main():
    samples = load_samples()
    print(LINE)
    print(" PASSWORD SECURITY ANALYSIS LAB - LOCAL DEMONSTRATION")
    print(LINE)
    print("Data source: invented examples only | Mode: offline\n")

    print("[1] PASSWORD STRENGTH ASSESSMENT")
    ratings = {n: strength(p) for n, p in samples.items()}
    for n, r in ratings.items():
        print(f"  {n:<9} -> {r}")

    print("\n[2] HASHING DEMONSTRATION (SHA-256, sample only)")
    hashes = {n: sha256(p) for n, p in samples.items()}
    for n, h in hashes.items():
        print(f"  {n}: {h[:32]}... (truncated for display)")

    print("\n[3] BOUNDED SYNTHETIC MATCHING CONCEPT")
    candidates = ["password", "welcome123", "letmein"]
    matched = bounded_match(hashes["sample_1"], candidates)
    print(f"  Candidate set size: {len(candidates)}")
    print(f"  Synthetic verifier match: {'YES' if matched else 'NO'}")
    print("  This is a classroom-only example; no real credentials or hashes.")

    print("\n[4] DEFENSIVE RECOMMENDATIONS")
    for tip in ("Use long, unique passwords or passphrases.",
                "Use a reputable password manager.",
                "Enable multi-factor authentication (MFA).",
                "Store passwords with Argon2id, bcrypt, or scrypt."):
        print(f"  - {tip}")

    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sample", "strength", "sha256_prefix"])
        for n in samples:
            w.writerow([n, ratings[n], hashes[n][:32]])

    print("\nRESULT: Demo completed successfully.")
    print(LINE)


if __name__ == "__main__":
    main()
