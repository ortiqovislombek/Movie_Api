# 🎬 Movie API

Django REST Framework asosida qurilgan kino boshqaruv API loyihasi. Foydalanuvchilar kinolarni ko'rish, izoh qoldirish va baholash imkoniyatiga ega. Admin foydalanuvchilar kino va kategoriyalarni boshqarishi mumkin.

---

## 🛠️ Texnologiyalar

| Texnologiya | Versiya |
|---|---|
| Python | 3.11+ |
| Django | 5.2 |
| Django REST Framework | 3.17 |
| SimpleJWT | 5.5 |
| SQLite | (default) |

---

## 📁 Loyiha strukturasi

```
project/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── main/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── manage.py
└── requirements.txt
```

---

## ⚙️ O'rnatish

### 1. Reponi klonlash

```bash
git clone https://github.com/username/movie-api.git
cd movie-api
```

### 2. Virtual muhit yaratish va faollashtirish

```bash
python -m venv env

# Windows
env\Scripts\activate

# macOS / Linux
source env/bin/activate
```

### 3. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. Ma'lumotlar bazasini sozlash

```bash
python manage.py migrate
```

### 5. Admin foydalanuvchi yaratish

```bash
python manage.py createsuperuser
```

### 6. Serverni ishga tushirish

```bash
python manage.py runserver
```

Server manzili: `http://127.0.0.1:8000/`

---

## 📌 API Endpointlar

### 🔐 Authentication

| Method | Endpoint | Tavsif | Ruxsat |
|--------|----------|--------|--------|
| `POST` | `/api/v1/register/` | Ro'yxatdan o'tish | Hamma |
| `POST` | `/api/v1/login/` | Token olish (login) | Hamma |
| `POST` | `/api/v1/token/refresh/` | Tokenni yangilash | Hamma |

---

### 🎥 Movies (Kinolar)

| Method | Endpoint | Tavsif | Ruxsat |
|--------|----------|--------|--------|
| `GET` | `/api/v1/movies/` | Barcha kinolar ro'yxati | Hamma |
| `GET` | `/api/v1/movies/{id}/` | Bitta kino (batafsil) | Hamma |
| `POST` | `/api/v1/movies/` | Yangi kino qo'shish | Admin |
| `PUT` | `/api/v1/movies/{id}/` | Kinoni to'liq yangilash | Admin |
| `PATCH` | `/api/v1/movies/{id}/` | Kinoni qisman yangilash | Admin |
| `DELETE` | `/api/v1/movies/{id}/` | Kinoni o'chirish | Admin |

**Query parametrlar:**

| Parametr | Misol | Tavsif |
|---|---|---|
| `search` | `?search=spiderman` | Nom yoki tavsif bo'yicha qidirish |
| `ordering` | `?ordering=-release_date` | Tartiblash (`-` = kamayish tartibida) |
| `page` | `?page=2` | Sahifa raqami |
| `page_size` | `?page_size=10` | Sahifadagi elementlar soni (max: 30) |

---

### 🗂️ Categories (Kategoriyalar)

| Method | Endpoint | Tavsif | Ruxsat |
|--------|----------|--------|--------|
| `GET` | `/api/v1/categories/` | Barcha kategoriyalar | Hamma |
| `GET` | `/api/v1/categories/{id}/` | Bitta kategoriya | Hamma |
| `POST` | `/api/v1/categories/` | Yangi kategoriya qo'shish | Admin |
| `PUT` | `/api/v1/categories/{id}/` | Kategoriyani yangilash | Admin |
| `DELETE` | `/api/v1/categories/{id}/` | Kategoriyani o'chirish | Admin |

**Query parametrlar:**

| Parametr | Misol | Tavsif |
|---|---|---|
| `search` | `?search=action` | Nom bo'yicha qidirish |
| `ordering` | `?ordering=name` | Tartiblash |

---

### 💬 Comments (Izohlar)

| Method | Endpoint | Tavsif | Ruxsat |
|--------|----------|--------|--------|
| `GET` | `/api/v1/comments/` | Barcha izohlar | Hamma |
| `GET` | `/api/v1/comments/?movie={id}` | Bitta film izohlari | Hamma |
| `POST` | `/api/v1/comments/` | Izoh qo'shish | Login bo'lgan |
| `PUT` | `/api/v1/comments/{id}/` | Izohni yangilash | Login bo'lgan |
| `DELETE` | `/api/v1/comments/{id}/` | Izohni o'chirish | Login bo'lgan |

---

### ⭐ Ratings (Baholash)

| Method | Endpoint | Tavsif | Ruxsat |
|--------|----------|--------|--------|
| `GET` | `/api/v1/ratings/` | Barcha baholashlar | Hamma |
| `GET` | `/api/v1/ratings/?movie={id}` | Film baholashlari | Hamma |
| `POST` | `/api/v1/ratings/` | Baholash (like/dislike) | Login bo'lgan |

---

## 💡 Foydalanish misollari

### 1. Ro'yxatdan o'tish

```http
POST /api/v1/register/
Content-Type: application/json

{
    "username": "islombek",
    "email": "islombek@email.com",
    "password": "parol123"
}
```

**Javob:**
```json
{
    "id": 1,
    "username": "islombek",
    "email": "islombek@email.com"
}
```

---

### 2. Login (Token olish)

```http
POST /api/v1/login/
Content-Type: application/json

{
    "username": "islombek",
    "password": "parol123"
}
```

**Javob:**
```json
{
    "access": "eyJhbGciOiJIUzI1NiIsInR5...",
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5..."
}
```

---

### 3. Kinolar ro'yxatini olish

```http
GET /api/v1/movies/?search=spider&ordering=-release_date&page=1
```

---

### 4. Yangi kino qo'shish (Admin)

```http
POST /api/v1/movies/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "title": "Inception",
    "description": "Orzular ichida sayohat",
    "release_date": "2010-07-16",
    "duration": 148,
    "director": "Christopher Nolan",
    "categories": [1, 2]
}
```

---

### 5. Izoh qoldirish

```http
POST /api/v1/comments/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "movie": 1,
    "text": "Ajoyib film, tavsiya qilaman!"
}
```

---

### 6. Kinoni baholash (Like / Dislike)

```http
POST /api/v1/ratings/
Authorization: Bearer <access_token>
Content-Type: application/json

{
    "movie": 1,
    "rating": "like"
}
```

> `rating` qiymati: `"like"` yoki `"dislike"`

---

### 7. Tokenni yangilash

```http
POST /api/v1/token/refresh/
Content-Type: application/json

{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5..."
}
```

---

## 🔑 JWT Token haqida

- **Access token** muddati: `60 daqiqa`
- **Refresh token** muddati: `7 kun`
- Token so'rovga quyidagicha qo'shiladi:

```
Authorization: Bearer <access_token>
```

---

## 🗄️ Ma'lumotlar modellari

### Movie
| Maydon | Turi | Tavsif |
|---|---|---|
| `title` | CharField | Film nomi |
| `description` | TextField | Tavsif |
| `release_date` | DateField | Chiqqan sanasi |
| `duration` | IntegerField | Davomiyligi (daqiqa) |
| `director` | CharField | Rejissyor |
| `categories` | ManyToMany | Kategoriyalar |

### Comment
| Maydon | Turi | Tavsif |
|---|---|---|
| `user` | ForeignKey | Foydalanuvchi |
| `movie` | ForeignKey | Film |
| `text` | TextField | Izoh matni |

### Rating
| Maydon | Turi | Tavsif |
|---|---|---|
| `user` | ForeignKey | Foydalanuvchi |
| `movie` | ForeignKey | Film |
| `rating` | CharField | `like` yoki `dislike` |

---

## 📄 Litsenziya

Bu loyiha [MIT](LICENSE) litsenziyasi ostida tarqatiladi.