🔐 Encryption Web App (Flask + MongoDB)

A secure web application that allows users to encrypt and decrypt text (or data) using strong encryption methods, with all encrypted records stored in a MongoDB database.

🚀 Features

Text Encryption – Users can input plain text, which is encrypted (AES/Fernet).

Secure Storage – Encrypted data is saved in MongoDB with timestamps & metadata.

Decryption – Retrieve and decrypt stored data when needed.

Flask Web Interface – Simple UI for entering, encrypting, and decrypting data.

Data Persistence – MongoDB ensures encrypted content is safely stored for future access.

🛠️ Tech Stack

Backend: Flask (Python)

Database: MongoDB (PyMongo)

Encryption: Python cryptography (Fernet/AES)

Frontend: HTML + Bootstrap

📌 Workflow

User enters plain text in the web form.

The app encrypts the text using a secure key.

Encrypted text is stored in MongoDB with metadata.

User can later request decryption → app fetches from MongoDB and decrypts it.

🎯 Use Cases

Securely storing sensitive notes/messages.

Learning project for Flask + MongoDB + Cryptography integration.

Foundation for larger security-focused apps.
