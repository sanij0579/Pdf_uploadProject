# 📑 Pdf Upload Project

**Pdf Upload Project** is a **Django-based web application** designed for **universities** to make the printing process easier and faster.  
Instead of sending PDFs via email, students can **directly upload their files** on the website, and the **reception staff** can **download and print** them instantly.  

This helps in **avoiding queues**, **saving time**, and making the process **efficient**.

---

## 🎯 Project Purpose

At universities, students often need to get documents printed at the **reception desk**.  
Usually, they send PDFs via email, which causes **delays** and **long queues**.  
This project **solves the problem** by providing a **direct upload and download platform**.

---

## 🚀 Features

- 📤 **Student Uploads PDF** → Simple, quick, and direct
- 📥 **Reception Access** → Staff can directly view and download PDFs
- 🗂️ **Centralized Dashboard** → All uploaded PDFs are visible in one place
- 🔍 **Search & Filter** → Reception can easily find student files *(if implemented)*
- ⏳ **Time-Saving** → No need to wait in queues
- 📱 **Responsive Design** → Works on both desktop and mobile

---

## 🛠️ Tech Stack

- **Backend:** Django 5+
- **Frontend:** HTML, CSS, Bootstrap / Tailwind *(if used)*
- **Database:** SQLite (default)
- **Language:** Python 3.12+
- **Dependencies:**  
  - Django  
  - Pillow *(if file handling is used)*  
  - Crispy Forms *(optional)*  

---

## 📦 Installation & Setup

Follow these steps to set up **Pdf Upload Project** locally:

### 1️⃣ Clone the Repository

git clone https://github.com/sanij0579/Pdf_uploadProject.git

cd Pdf_uploadProject


2️⃣ Create a Virtual Environment
python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Apply Database Migrations
python manage.py migrate

5️⃣ Create Superuser (Optional, for Reception Dashboard)
python manage.py createsuperuser

6️⃣ Run the Development Server
python manage.py runserver
Now, open your browser and visit:
http://127.0.0.1:8000/ 🎉

🧑‍💻 Usage

For Students
	1.	Open the website
	2.	Upload your PDF document
	3.	Get a unique ID or confirmation

For Reception
	1.	Login to the reception dashboard
	2.	View the list of uploaded PDFs
	3.	Download and print instantly

⸻

🎓 University Project Use Case

This project is specially designed for college/university receptions:
	•	Students don’t need to email PDFs anymore
	•	Reception staff saves time by directly accessing uploaded files
	•	Reduces crowds at the reception desk
