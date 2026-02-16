# 🔐 Advanced Password Security Analyzer

A Python-based password evaluation tool that simulates real-world attack models including brute-force, dictionary, hybrid, and credential stuffing attacks.

This project demonstrates practical cybersecurity concepts using entropy modeling and a real leaked password dataset.

---

## 🚀 Features

- 🔢 Entropy-based brute-force crack time estimation  
- 📖 Dictionary attack simulation using RockYou dataset (200K subset)  
- 🔄 Hybrid attack detection (dictionary word + numeric patterns)  
- 🕵️ Credential stuffing risk detection (personal information match)  
- 📊 Final strength scoring system (0–100)  
- 🏷 Security level classification (Very Weak → Extremely Strong)

---

## 🧠 Attack Models Simulated

| Attack Type | Description |
|-------------|-------------|
| Brute Force | Estimates crack time using Shannon entropy |
| Dictionary Attack | Checks password against real leaked password dataset |
| Hybrid Attack | Detects dictionary word + number combinations |
| Credential Stuffing | Detects password reuse based on personal info |

---

## 📂 Project Structure
Advanced-Password-Security-Analyzer/
│
├── src/
│ └── password_analyzer.py
│
├── notebooks/
│ └── Advanced_Password_Security_Analyzer.ipynb
│
├── data/ (ignored from Git)
│ └── rockyou.txt
│
├── README.md
├── requirements.txt
└── .gitignore


---

## 📥 Dataset

This project uses the **RockYou Password Dataset**, one of the most widely referenced leaked password collections in cybersecurity research.

Download it from Drive:

👉 https://drive.google.com/file/d/18l2-tt7GQKMVVFKEV0Xei7HqOxOU1vAZ/view?usp=drive_link

After downloading:

1. Extract the file.
2. Place `rockyou.txt` inside the `data/` folder.

⚠ Note: The dataset is large (~140MB) and is intentionally excluded from this repository using `.gitignore`.






