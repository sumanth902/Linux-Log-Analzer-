# 🔍 Linux Log Analyzer

A Python-based Linux Log Analyzer developed on Kali Linux to analyze authentication logs and detect suspicious login activities. This project helps identify failed login attempts, successful logins, invalid usernames, sudo usage, and possible brute-force attacks by generating an automated security report.

---

## 📌 Features

- Analyze Linux authentication logs
- Detect failed SSH login attempts
- Detect successful SSH logins
- Detect invalid usernames
- Detect sudo command usage
- Identify possible brute-force attacks
- Generate an automated security report
- Works with real Kali Linux logs using `journalctl`

---

## 🛠 Technologies Used

- Python 3
- Kali Linux
- Regular Expressions (Regex)
- Collections (Counter)
- Linux Journal Logs (`journalctl`)

---

## 📂 Project Structure

```
Linux-Log-Analyzer/
│
├── analyzer.py
├── logs/
│   └── auth.log
├── reports/
│   └── report.txt
└── README.md
```
## Usage

Generate your own authentication log:

```bash
journalctl | grep -E "Accepted password|Failed password|Invalid user|sudo" > logs/auth.log
```

Run the analyzer:

```bash
python3 analyzer.py
```

The generated report will be saved in `reports/report.txt`.
---

## 🚀 How to Run

### Clone the Repository

```bash
git clone https://github.com/your-username/Linux-Log-Analyzer.git
cd Linux-Log-Analyzer
```

### Export Live SSH Logs (Kali Linux)

```bash
journalctl | grep -E "Accepted password|Failed password|Invalid user|sudo" > logs/auth.log
```

### Run the Analyzer

```bash
python3 analyzer.py
```

---

## 📊 Sample Output

```
========== Linux Log Analyzer Report ==========

Total Log Entries : 120

Failed Login Attempts : 15

Successful Logins : 8

Sudo Commands Used : 6

Invalid User Attempts : 4

Top Failed Login IPs:

192.168.1.100 --> 10 attempts

203.0.113.15 --> 5 attempts

Possible Brute Force Attacks:

192.168.1.100 --> 10 failed attempts
```

---

## 🎯 Learning Outcomes

This project helped me learn:

- Linux Log Analysis
- Authentication Logs
- SSH Security
- Python File Handling
- Regular Expressions (Regex)
- Cybersecurity Fundamentals
- Brute Force Detection
- Report Generation

---

## 🔮 Future Improvements

- Real-time log monitoring
- CSV/PDF report export
- Email alerts
- Telegram notifications
- Web dashboard using Flask
- Interactive command-line interface
- Colorful terminal output
- Log filtering by date and IP address

---

## 👨‍💻 Author

**Sumanth**

Cybersecurity Enthusiast | Python Developer | Linux Learner

---

## ⭐ If you found this project useful, consider giving it a star!
