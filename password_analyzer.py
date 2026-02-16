"""
Advanced Password Security Analyzer
Simulates:
- Brute-force attack (entropy-based)
- Dictionary attack (RockYou subset)
- Hybrid attack (word + numbers)
- Credential stuffing risk
"""

import math
import re
import string


# =====================================================
# ENTROPY & BRUTE FORCE SECTION
# =====================================================

def get_charset_size(password: str) -> int:
    size = 0

    if any(c.islower() for c in password):
        size += 26
    if any(c.isupper() for c in password):
        size += 26
    if any(c.isdigit() for c in password):
        size += 10
    if any(c in string.punctuation for c in password):
        size += len(string.punctuation)

    return size


def calculate_entropy(password: str) -> float:
    charset_size = get_charset_size(password)

    if charset_size == 0:
        return 0.0

    entropy = len(password) * math.log2(charset_size)
    return round(entropy, 2)


def estimate_bruteforce_time(entropy: float) -> float:
    guesses_per_second = 1e9  # Simulating modern GPU
    total_combinations = 2 ** entropy
    seconds = total_combinations / guesses_per_second
    return seconds


def format_time(seconds: float) -> str:
    if seconds < 60:
        return f"{round(seconds, 2)} seconds"
    elif seconds < 3600:
        return f"{round(seconds / 60, 2)} minutes"
    elif seconds < 86400:
        return f"{round(seconds / 3600, 2)} hours"
    elif seconds < 31536000:
        return f"{round(seconds / 86400, 2)} days"
    else:
        return f"{round(seconds / 31536000, 2)} years"


# =====================================================
# DICTIONARY SECTION
# =====================================================

def load_large_dictionary(filepath: str, limit: int = 200000) -> set:
    passwords = set()

    with open(filepath, "r", encoding="latin-1") as file:
        for i, line in enumerate(file):
            passwords.add(line.strip().lower())

            if i >= limit:
                break

    return passwords


def dictionary_attack_check(password: str, common_passwords: set) -> bool:
    return password.lower() in common_passwords


# =====================================================
# HYBRID ATTACK SECTION
# =====================================================

def hybrid_attack_check(password: str, common_passwords: set) -> bool:
    lower_pass = password.lower()

    # Extract alphabet-only chunks
    words = re.findall(r"[a-zA-Z]+", lower_pass)

    for w in words:
        if len(w) >= 4 and w in common_passwords:
            if re.search(r"\d+", lower_pass):
                return True

    return False


# =====================================================
# CREDENTIAL STUFFING SECTION
# =====================================================

def personal_info_check(password: str, email: str = None, name: str = None) -> bool:
    password = password.lower()

    if email:
        email_username = email.split("@")[0].lower()
        if email_username in password:
            return True

    if name and name.lower() in password:
        return True

    return False


def credential_stuffing_risk(password: str,
                              common_passwords: set,
                              email: str = None,
                              name: str = None) -> bool:

    if dictionary_attack_check(password, common_passwords):
        return True

    if personal_info_check(password, email, name):
        return True

    return False


# =====================================================
# FINAL SCORING SYSTEM
# =====================================================

def calculate_strength_score(password: str,
                              common_passwords: set,
                              email: str = None,
                              name: str = None) -> tuple:

    score = 0

    entropy = calculate_entropy(password)

    # Entropy scoring
    if entropy < 28:
        score += 10
    elif entropy < 50:
        score += 30
    elif entropy < 80:
        score += 60
    else:
        score += 80

    # Length bonus
    if len(password) >= 12:
        score += 10
    if len(password) >= 16:
        score += 10

    # Risk penalties
    if dictionary_attack_check(password, common_passwords):
        score -= 30

    if hybrid_attack_check(password, common_passwords):
        score -= 20

    if credential_stuffing_risk(password, common_passwords, email, name):
        score -= 20

    # Clamp score between 0 and 100
    score = max(0, min(100, score))

    # Label
    if score < 30:
        label = "Very Weak"
    elif score < 50:
        label = "Weak"
    elif score < 70:
        label = "Moderate"
    elif score < 85:
        label = "Strong"
    else:
        label = "Extremely Strong"

    return score, label


# =====================================================
# MASTER ANALYZER FUNCTION
# =====================================================

def analyze_password(password: str,
                     common_passwords: set,
                     email: str = None,
                     name: str = None):

    print("\n🔍 Analyzing Password...\n")

    entropy = calculate_entropy(password)
    brute_time = estimate_bruteforce_time(entropy)

    print(f"Entropy: {entropy}")
    print(f"Brute-force crack time: {format_time(brute_time)}")

    # Attack checks
    if dictionary_attack_check(password, common_passwords):
        print("⚠ Dictionary Attack Risk Detected")

    if hybrid_attack_check(password, common_passwords):
        print("⚠ Hybrid Attack Risk Detected")

    if credential_stuffing_risk(password, common_passwords, email, name):
        print("⚠ Credential Stuffing Risk Detected")

    # Final score
    score, label = calculate_strength_score(
        password, common_passwords, email, name
    )

    print(f"\nFinal Strength Score: {score}/100")
    print(f"Security Level: {label}")

    print("\nAnalysis Complete.\n")