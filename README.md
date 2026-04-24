# 🔐 AES File Encryption & Decryption Tool

A secure file encryption and decryption application built in Python using Advanced Encryption Standard (AES). This tool allows users to protect sensitive files with password-based encryption, ensuring confidentiality and data integrity.

---

## 🚀 Features

* 🔒 AES-GCM based encryption (secure & authenticated)
* 🔑 Password-based key generation using SHA-256
* 📂 Supports encryption of any file type
* 🛡️ Detects incorrect password or file tampering
* 💻 Simple command-line interface (CLI)

---

## 🛠️ Technologies Used

* Python
* PyCryptodome
* Cryptography Concepts (AES, Hashing, Secure File Handling)

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/Shreyansh-Sharma23/AES-Encrypter-Decrypter.git
cd AES-Encrypter-Decrypter
```

2. Install dependencies:

```bash
pip install pycryptodome
```

---

## ▶️ Usage

Run the program:

```bash
python aes_enc_dec.py
```

### 🔐 Encryption

* Enter `E`
* Provide file name (e.g., `test.txt`)
* Enter password
  ➡ Output: `test.txt.enc`

### 🔓 Decryption

* Enter `D`
* Provide encrypted file (e.g., `test.txt.enc`)
* Enter same password
  ➡ Output: `test.txt_decrypted`

---

## ⚠️ Important Notes

* Use the **same password** for encryption and decryption
* Do not modify the `.enc` file manually
* Keep your password secure

---

## 📁 Project Structure

```
AES-Encrypter-Decrypter/
│── aes_enc_dec.py
│── README.md
│── requirements.txt
│── .gitignore
```

---

## 🎯 Future Improvements

* GUI interface (Tkinter)
* Password strength checker
* Multi-file encryption support
* Drag-and-drop functionality

---

## 👨‍💻 Author

Shreyansh Sharma

---

## 📜 License

This project is licensed under the MIT License.
