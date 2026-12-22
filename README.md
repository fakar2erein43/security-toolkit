# Security Toolkit

أداة بايثون بسيطة لتعلم أساسيات الأمن السيبراني.

## المميزات

- **فحص قوة كلمة المرور** — يتحقق من الطول، التنوع، ووجودها بقوائم الباسوردات الشائعة المسربة
- **فحص الروابط المشبوهة** — يدوّر على علامات تصيّد شائعة (phishing)
- **Hash وبصمة الملفات** — يولّد MD5 و SHA256 لأي نص أو ملف
- **فحص المنافذ الشائعة** — يفحص منافذ مثل 21, 22, 80, 443 على أي عنوان
- **مولّد كلمات مرور عشوائية** — بطول قابل للتخصيص، باستخدام مكتبة secrets الآمنة

## المتطلبات

- Python 3.9 أو أحدث (بدون أي مكتبات خارجية إضافية)

## طريقة التشغيل

git clone https://github.com/fakar2erein43/security-toolkit.git
cd security-toolkit/security_toolkit
python3 main.py

## مثال

=== Security Toolkit ===
1. Check password strength
2. Check suspicious link
3. Hash text
4. Scan common ports
5. Generate password
6. File fingerprint
7. Exit
Choose an option (1-7): 1
Enter password: MyPass123!
Strength: Strong

## الهيكل

security_toolkit/
- main.py            : القائمة الرئيسية
- password_tools.py  : فحص وتوليد كلمات المرور
- link_tools.py      : فحص الروابط المشبوهة
- hash_tools.py      : Hashing للنصوص والملفات
- network_tools.py   : فحص المنافذ

## ملاحظة

هذا مشروع تعليمي لممارسة بايثون وأساسيات الأمن السيبراني، وليس أداة إنتاجية جاهزة للاستخدام الاحترافي الكامل.
