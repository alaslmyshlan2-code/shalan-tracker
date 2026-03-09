from flask import Flask, request, session, redirect
import os

app = Flask(__name__)
# مفتاح تشفير للجلسة (ضروري لعمل الرمز السري)
app.secret_key = os.environ.get('SECRET_KEY', 'shammari_2026_top_secret')

# الرمز السري الذي ستستخدمه للدخول من متصفح هاتفك
MY_PASSWORD = "123" 
coords = {"lat": "0", "lon": "0", "bat": "0"}

@app.route('/')
def home():
    if not session.get('logged_in'):
        return '''
            <div style="text-align:center; margin-top:50px; font-family:Arial; direction:rtl;">
                <h2 style="color: #333;">لوحة تتبع شعلان - Render</h2>
                <p>يرجى إدخال الرمز السري للوصول للموقع</p>
                <form method="post" action="/login">
                    <input type="password" name="password" placeholder="أدخل الرمز السري" style="padding:12px; border-radius:5px; border:1px solid #ccc;">
                    <br><br>
                    <button type="submit" style="padding:10px 20px; background:#007bff; color:white; border:none; border-radius:5px; cursor:pointer;">دخول الآمن</button>
                </form>
            </div>
        '''
    return f"""
    <div style="text-align:center; font-family:Arial; direction:rtl; padding:20px;">
        <h2 style="color:#007bff;">الموقع المباشر للهاتف</h2>
        <div style="background:#f9f9f9; padding:25px; border-radius:15px; border:1px solid #ddd; display:inline-block; min-width:250px;">
            <p style="font-size:18px;"><b>خط العرض:</b> <span style="color:red;">{coords['lat']}</span></p>
            <p style="font-size:18px;"><b>خط الطول:</b> <span style="color:red;">{coords['lon']}</span></p>
            <p style="font-size:18px;"><b>نسبة البطارية:</b> {coords['bat']}%</p>
        </div>
        <br><br>
        
