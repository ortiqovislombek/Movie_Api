# Movie API

## API Endpointlar

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/register/` | Ro'yxatdan o'tish |
| POST | `/api/v1/token/` | Token olish (login) |
| POST | `/api/v1/token/refresh/` | Token yangilash |

### Movies
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/movies/` | Barcha kinolar |
| GET | `/api/v1/movies/{id}/` | Bir kino |
| POST | `/api/v1/movies/` | Kino qo'shish (admin) |
| PUT | `/api/v1/movies/{id}/` | Kinoni yangilash (admin) |
| DELETE | `/api/v1/movies/{id}/` | Kinoni o'chirish (admin) |

**Filtering:**
- Qidirish: `?search=spiderman`
- Tartiblash: `?ordering=-release_date` (eng yangi)
- Sahifalash: `?page=2&page_size=10`

### Categories
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/categories/` | Barcha kategoriyalar |
| POST | `/api/v1/categories/` | Kategoriya qo'shish (admin) |

**Filtering:**
- Qidirish: `?search=action`
- Tartiblash: `?ordering=name`

### Comments
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/comments/` | Barcha kommentlar |
| GET | `/api/v1/comments/?movie=1` | Film kommentlari |
| POST | `/api/v1/comments/` | Komment qo'shish |

**Request body:**
```json
{
    "movie": 1,
    "text": "Ajoyib film!"
}