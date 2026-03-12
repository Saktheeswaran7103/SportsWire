# ⚡ SportsWire — Sports Blog Platform

## 📸 Preview

> A modern, dark-themed sports blog with breaking news, live stats, and a full editorial workflow.

---

## ✨ Features

- 🔴 **Breaking News Ticker** — highlight urgent stories across the top
- 🌙 **Dark / Light Mode** — saved per user via localStorage
- ❤️ **Likes & Bookmarks** — AJAX powered, no page reload
- 💬 **Comments** — readers can engage on every article
- 🔍 **Search Autocomplete** — instant results as you type
- 📊 **Reading Stats** — views, likes, comments, read time per article
- 🔥 **Trending Sidebar** — top articles by view count
- 📧 **Newsletter** — email subscription system
- 📱 **Fully Responsive** — works on all screen sizes
- ✏️ **Full CRUD** — create, edit, delete your articles
- 🏷️ **Categories** — filter articles by sport
- 🔗 **Social Share** — Twitter, Facebook, WhatsApp, copy link
- 📈 **Reading Progress Bar** — shows scroll progress on articles
- 🛡️ **Admin Panel** — full Django admin for superusers

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5.2.7 |
| Database | PostgreSQL (Neon) |
| Image Storage | Cloudinary |
| Frontend | Bootstrap 5 + Custom CSS |
| Fonts | Bebas Neue + Barlow |
| Icons | Font Awesome 6 |
| Hosting | Render |
| Static Files | WhiteNoise |

---

## 🚀 Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/Saktheeswaran7103/SportsWire.git
cd SportsWire/SportsBlog
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run migrations**
```bash
python manage.py migrate
```

**4. Create superuser**
```bash
python manage.py createsuperuser
```

**5. Start server**
```bash
python manage.py runserver
```



<div align="center">
Built with ❤️ for sports fans everywhere
</div>
