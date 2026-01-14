## 🚀 Features

- ⏰ CRON job runs every **5 minutes** by default
- 🌐 Downloads image from a public source (`https://picsum.photos`)
- 🖼️ Saves original image + **100×100 thumbnail**
- 🆔 Unique filenames for each image
- 🎛️ **Start / Stop CRON job from Django Admin**
- 🛠️ Uses `django-cron` (no Celery required)

---

## 📁 Project Structure

```

django_image_cron/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── django_image_cron/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── image_cron/
│   ├── admin.py
│   ├── models.py
│   ├── cron.py
│   ├── apps.py
│   └── migrations/
│
└── media/
└── images/

```

---

## 🧰 Requirements

- Python **3.9+**
- Django **4.2+**
- django-cron **0.6.0+**

### `requirements.txt`

```

Django>=4.2,<5.0
django-cron>=0.6.0
requests
Pillow

````

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Project & Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
````

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 4️⃣ Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

---

### 5️⃣ Run Development Server

```bash
python manage.py runserver
```

Open browser:

```
http://127.0.0.1:8000/admin/
```

Login using your superuser credentials.

---

## 🎛️ Using the Admin Dashboard (Start / Stop CRON)

### Step 1: Create CRON Control Entry (One-Time)

```bash
python manage.py shell
```

```python
from image_cron.models import CronJobControl
CronJobControl.objects.get_or_create(id=1, defaults={'is_enabled': True})
```

---

### Step 2: Control the CRON Job

1. Go to **Admin Dashboard**
2. Open **CRON Job Control**
3. Toggle **is_enabled**

   * ✅ Checked → CRON runs
   * ❌ Unchecked → CRON stops
4. Save

✔ No server restart required
✔ Takes effect on next CRON execution

---

## ⏰ Running the CRON Job

### ▶️ Manual Run (For Testing)

```bash
python manage.py runcrons
```

Check:

```
media/images/
```

You should see:

```
<uuid>.jpg
<uuid>_thumb.jpg
```

---

### 🔁 Automatic Run (System CRON – Linux)

Edit crontab:

```bash
crontab -e
```

Add:

```bash
*/5 * * * * /full/path/to/.venv/bin/python /full/path/to/manage.py runcrons >> ~/cron.log 2>&1
```

⚠️ Notes:

* Use **absolute paths**
* Do **NOT** use quotes in crontab
* Avoid special characters in folder names

---

## 🖼️ Image Storage

* Original image: `media/images/<uuid>.jpg`
* Thumbnail: `media/images/<uuid>_thumb.jpg`
* Thumbnail size: **100 × 100**

---

## 🧠 How Start / Stop Works

* CRON job always runs on schedule
* Before executing, it checks:

  ```python
  CronJobControl.is_enabled
  ```
* If `False` → job exits immediately

This is the **recommended and safe** way to control CRON jobs in Django.

---