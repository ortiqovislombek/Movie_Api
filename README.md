<div align="center">
  
  <!-- Animated Logo -->
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=40&duration=3000&pause=1000&color=2CA5E0&center=true&vCenter=true&width=500&lines=🎬+MOVIE+PLATFORM" alt="Typing SVG" />
  
  <br/>
  
  <!-- Badges -->
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=flat-square&labelColor=black&logo=github" alt="Version"/>
  <img src="https://img.shields.io/badge/django-4.2.7-green?style=flat-square&labelColor=black&logo=django" alt="Django"/>
  <img src="https://img.shields.io/badge/drf-3.14.0-red?style=flat-square&labelColor=black&logo=django" alt="DRF"/>
  <img src="https://img.shields.io/badge/license-MIT-yellow?style=flat-square&labelColor=black" alt="License"/>
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square&labelColor=black" alt="PRs"/>
  
  <br/>
  <br/>
  
  <!-- Main Banner -->
  <table align="center" border="0">
     <tr>
      <td width="60%" align="center">
        <h2>✨ Kinofilmlar platformasi uchun<br/>to'liq RESTful API</h2>
        <p align="center">
          <b>🎬 Filmlar • ⭐ Baholash • 💬 Izohlar • 📧 Email xabarlar</b>
        </p>
        <br/>
        <a href="https://your-api-url.com/swagger/">
          <img src="https://img.shields.io/badge/📖-API dokumentatsiya-2CA5E0?style=for-the-badge" alt="API Docs"/>
        </a>
        <a href="#-ornatish">
          <img src="https://img.shields.io/badge/📥-O'rnatish-success?style=for-the-badge" alt="Install"/>
        </a>
       </td>
      <td width="40%" align="center">
        <img src="https://img.icons8.com/fluency/240/null/movie-projector.png" width="200"/>
       </td>
     </tr>
   </table>
  
  <!-- Animated Divider -->
  <img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" width="100%"/>
  
</div>

<br/>

## 🌟 **Asosiy imkoniyatlar**

<div align="center">
  
|  |  |  |
|:-:|:-:|:-:|
| <img src="https://img.icons8.com/fluency/96/null/user-male-circle.png" width="60"/><br/><b>👤 Foydalanuvchilar</b><br/><sub>Ro'yxatdan o'tish<br/>JWT autentifikatsiya</sub> | <img src="https://img.icons8.com/fluency/96/null/movie-projector.png" width="60"/><br/><b>🎬 Filmlar</b><br/><sub>CRUD operatsiyalari<br/>Rasmlar yuklash</sub> | <img src="https://img.icons8.com/fluency/96/null/star.png" width="60"/><br/><b>⭐ Baholash</b><br/><sub>5 yulduzli tizim<br/>Like/Dislike</sub> |
| <img src="https://img.icons8.com/fluency/96/null/comments.png" width="60"/><br/><b>💬 Izohlar</b><br/><sub>Izoh qoldirish<br/>Tahrirlash va o'chirish</sub> | <img src="https://img.icons8.com/fluency/96/null/email.png" width="60"/><br/><b>📧 Xabarlar</b><br/><sub>Yangi filmlar haqida<br/>Email xabarnomalar</sub> | <img src="https://img.icons8.com/fluency/96/null/filter.png" width="60"/><br/><b>🔍 Filtrlash</b><br/><sub>Qidirish, saralash<br/>Paginatsiya</sub> |
| <img src="https://img.icons8.com/fluency/96/null/shield.png" width="60"/><br/><b>🛡️ Permissionlar</b><br/><sub>Admin huquqlari<br/>Owner huquqlari</sub> | <img src="https://img.icons8.com/fluency/96/null/test-passed.png" width="60"/><br/><b>🧪 Testlar</b><br/><sub>94% test qamrovi<br/>42+ test cases</sub> | <img src="https://img.icons8.com/fluency/96/null/api-settings.png" width="60"/><br/><b>📚 API docs</b><br/><sub>Swagger UI<br/>ReDoc</sub> |

</div>

<br/>

<!-- Gradient Divider -->
<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif"/>

<br/>

## 📸 **API misollari**

<div align="center">
  
| 🔐 **Authentication** | 🎬 **Filmlar** | ⭐ **Baholash** |
|:---:|:---:|:---:|
| <img src="https://img.icons8.com/fluency/96/null/login-rounded-right.png" width="70"/> | <img src="https://img.icons8.com/fluency/96/null/movie-projector.png" width="70"/> | <img src="https://img.icons8.com/fluency/96/null/like.png" width="70"/> |
| `POST /api/auth/login/` | `GET /api/movies/` | `POST /api/movies/1/like/` |

| 💬 **Izohlar** | 📧 **Xabarlar** | 🔍 **Filtering** |
|:---:|:---:|:---:|
| <img src="https://img.icons8.com/fluency/96/null/comments.png" width="70"/> | <img src="https://img.icons8.com/fluency/96/null/email.png" width="70"/> | <img src="https://img.icons8.com/fluency/96/null/filter.png" width="70"/> |
| `POST /api/movies/1/reviews/` | `GET /api/notifications/` | `GET /api/movies/?genre=action` |

</div>

<br/>

<!-- Animated Wave -->
<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif"/>

<br/>

## 🚀 **API Endpoint'lar**

<div align="center">
  
### 👤 **Authentication**

| Method | Endpoint | Tavsif | Auth |
|:------:|:---------|:-------|:----:|
| `POST` | `/api/auth/register/` | Ro'yxatdan o'tish | ❌ |
| `POST` | `/api/auth/login/` | Tizimga kirish | ❌ |
| `POST` | `/api/auth/logout/` | Chiqish | ✅ |
| `GET` | `/api/auth/profile/` | Profil ma'lumotlari | ✅ |
| `PUT` | `/api/auth/profile/` | Profilni yangilash | ✅ |

<br/>

### 🎬 **Filmlar**

| Method | Endpoint | Tavsif | Auth |
|:------:|:---------|:-------|:----:|
| `GET` | `/api/movies/` | Filmlar ro'yxati | ❌ |
| `POST` | `/api/movies/` | Yangi film qo'shish | ✅ (Admin) |
| `GET` | `/api/movies/{id}/` | Film detallari | ❌ |
| `PUT` | `/api/movies/{id}/` | Filmni yangilash | ✅ (Admin) |
| `DELETE` | `/api/movies/{id}/` | Filmni o'chirish | ✅ (Admin) |

<br/>

### ⭐ **Izohlar va Baholash**

| Method | Endpoint | Tavsif | Auth |
|:------:|:---------|:-------|:----:|
| `GET` | `/api/movies/{id}/reviews/` | Izohlar ro'yxati | ❌ |
| `POST` | `/api/movies/{id}/reviews/` | Izoh qo'shish | ✅ |
| `PUT` | `/api/movies/{id}/reviews/{rid}/` | Izohni yangilash | ✅ (Owner) |
| `DELETE` | `/api/movies/{id}/reviews/{rid}/` | Izohni o'chirish | ✅ (Owner) |
| `GET` | `/api/movies/{id}/like/` | Like/dislike statistikasi | ❌ |
| `POST` | `/api/movies/{id}/like/` | Like/dislike qo'yish | ✅ |

</div>

<br/>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif"/>

<br/>

## ⚡ **Tezkor misollar**

<div align="center">

| Siz yuborasiz | API javobi |
|:--------------|:-----------|
| `POST /api/auth/login/`<br/>`{"email":"user@example.com","password":"pass123"}` | `{"access":"eyJhbGc...","refresh":"eyJhbGc..."}` |
| `GET /api/movies/?genre=action&ordering=-imdb_rating` | `{"results":[{"title":"Inception","imdb_rating":8.8}]}` |
| `POST /api/movies/1/like/`<br/>`{"like_type":"like"}` | `{"status":"created","likes":125,"dislikes":12}` |
| `POST /api/movies/1/reviews/`<br/>`{"rating":5,"comment":"Ajoyib film!"}` | `{"id":1,"rating":5,"comment":"Ajoyib film!"}` |

</div>

<br/>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif"/>

<br/>

## 📥 **O'rnatish**

<div align="center">

### 🚀 **1-daqiqa: Tezkor o'rnatish**

</div>

```bash
# Repository ni yuklab olish
git clone https://github.com/yourusername/movie-platform.git
cd movie-platform

# Virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Paketlarni o'rnatish
pip install -r requirements.txt

# Sozlash
cp .env.example .env
# .env faylini tahrirlang

# Ma'lumotlar bazasini sozlash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic

# Ishga tushirish
python manage.py runserver
