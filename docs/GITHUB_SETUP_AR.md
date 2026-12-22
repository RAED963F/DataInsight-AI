# رفع المشروع إلى GitHub
فك الضغط، وافتح PowerShell داخل مجلد DataInsight-AI (حيث توجد README.md). شغّل المشروع أولاً بواسطة run_windows.bat. أنشئ مستودعاً فارغاً على GitHub بالاسم DataInsight-AI واختر Public إن رغبت بعرضه.
```powershell
git init
git config --local http.sslBackend openssl
git add .
git commit -m "Initial release v0.1.0"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/DataInsight-AI.git
git push -u origin main
```
استبدل YOUR-USERNAME باسم حسابك الحقيقي. افحص Actions بعد الرفع، ولا ترفع ملفات خاصة أو أوزان نماذج أو مجلد .venv. أرفق لقطة حقيقية بعد تجربة التطبيق. لا تسجل ميزات غير مختبرة كإنجازات مؤكدة.
