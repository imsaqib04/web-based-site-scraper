# Web-Based Site Scraper

This is a **Django web application** designed to scrape and display links from a user-provided URL.
It uses the `requests` and `BeautifulSoup` libraries to fetch and parse webpage content.
The scraped links are stored in a database and displayed in a clean table format.

---

## ✨ Features

* **Web Scraping**: Extracts all `<a>` (anchor) tags from a given URL.
* **Data Storage**: Saves both the `href` (address) and `string` (name) of each link to the database using the `Link` model.
* **User Interface**: Simple and clean web interface for entering a URL and viewing results.
* **Link Deletion**: Quickly clear all stored links from the database.

---

## 📂 Project Structure

* **`mysite/`** – Main Django project folder.

  * `urls.py`: Root URL configuration including `myapp` routes.
  * `settings.py`: Project settings including `sqlite3` DB setup.
* **`myapp/`** – Core application logic.

  * `views.py`: Handles scraping and deletion.
  * `models.py`: Defines `Link` model with `address` and `name` fields.
  * `urls.py`: Routes for `scrape` and `clear` views.
  * `templates/myapp/result.html`: Main UI template.

---

## 📋 Prerequisites

* Python
* Django
* `requests`
* `beautifulsoup4`

---

## ⚙ Installation & Setup

1. **Clone the repository:**

   ```bash
   git clone https://github.com/yourusername/web-based-site-scraper.git
   ```
2. **Navigate to the project directory:**

   ```bash
   cd web-based-site-scraper/mysite
   ```
3. **Create & activate a virtual environment** (recommended).
4. **Install dependencies:**

   ```bash
   pip install Django requests beautifulsoup4
   ```
5. **Run database migrations:**

   ```bash
   python manage.py migrate
   ```
6. **Start the development server:**

   ```bash
   python manage.py runserver
   ```

---

## 🚀 Usage

1. Open your browser and go to:

   ```
   http://127.0.0.1:8000/
   ```
2. Enter a valid URL and click **Scrape**.
3. The table will display all extracted links.
4. Click **Delete** to remove all saved links.

---

## 📸 Screenshot

**Homepage – URL Input & Scraped Results**
<img width="1918" height="937" alt="image" src="https://github.com/user-attachments/assets/6ac0948b-4643-40a4-9b3d-e8bbbd078fd4" />

<img width="1912" height="922" alt="image" src="https://github.com/user-attachments/assets/fd07b159-b252-4d35-807a-73bdff3584ab" />

<img width="1912" height="952" alt="image" src="https://github.com/user-attachments/assets/17410407-866c-4c0a-a25d-5cbdb382273b" />

<img width="1907" height="945" alt="image" src="https://github.com/user-attachments/assets/363cc065-b202-4d9a-a2fc-ae813c3890df" />


---

## 👤 Author

**Mohd Saqib**
📧 Email: [saqibansari2011@gmail.com]([saqibansari2011@gmail.com)
💻 GitHub: [imsaqib04](https://github.com/imsaqib04)

---

## 📜 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---
