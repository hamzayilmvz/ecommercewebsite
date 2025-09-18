# 🛒 Django E-Ticaret Uygulaması

Basit bir **e-ticaret web uygulaması**. Kullanıcılar kayıt olabilir, giriş yapabilir, ürünleri inceleyebilir, sepete ekleyip çıkarabilir ve ödeme adımına geçebilir.  
Amaç: **Django backend becerilerini** göstermek.

---

## 🚀 Özellikler
- Kullanıcı kayıt olma, giriş yapma, çıkış yapma ✅
- Ürün listeleme ✅
- Ürün detayları (fotoğraf, fiyat, açıklama) ✅
- Sepete ürün ekleme/çıkarma ✅
- Sepette ürün miktarını artırma/azaltma ✅
- Ödeme sayfası (dummy checkout) ✅
- Flash mesajlar (örnek: *“Sepete eklendi”*, *“Başarıyla çıkış yaptınız”*) ✅

---

## ⚙️ Kurulum

Projeyi klonla:
```bash
git clone https://github.com/kullaniciadi/ecommerce-django.git
cd ecommerce-django
Ortamı oluştur ve bağımlılıkları yükle:

bash
Kodu kopyala
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

pip install -r requirements.txt
Migrasyonları çalıştır:

bash
Kodu kopyala
python manage.py migrate
Süperuser oluştur (admin panel için):

bash
Kodu kopyala
python manage.py createsuperuser
Sunucuyu başlat:

bash
Kodu kopyala
python manage.py runserver
🛠️ Kullanılan Teknolojiler

Django 5.x

SQLite (default veritabanı)

HTML + CSS (basit tasarım)

Bootstrap/Tailwind eklenebilir (opsiyonel)

📌 Notlar

Proje tamamen backend showcase amacıyla yapılmıştır.

Frontend tarafı basit tutulmuştur, istenirse geliştirilip genişletilebilir.
