# 🛡️ IP Intelligence Pro

<div align="center">

**سیستم حرفه‌ای تحلیل و ارزیابی IP برای تشخیص تمیزی آی‌پی جهت ساخت اکانت‌های Google**

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.10+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

[Features](#-ویژگی‌ها) • [Installation](#-نصب) • [Usage](#-استفاده) • [API Keys](#-دریافت-api-key) • [Examples](#-مثال‌های-عملی)

</div>

---

## 📖 درباره پروژه

IP Intelligence Pro یک ابزار پیشرفته OSINT و Cyber Security است که با تحلیل جامع آدرس‌های IP، تعیین می‌کند آیا یک IP برای ساخت اکانت Google مناسب است یا خیر.

### 🎯 هدف اصلی

تشخیص **IP‌های تمیز** که:
- در هیچ بلک‌لیستی نباشند
- از نوع Residential یا Mobile باشند
- VPN/Proxy/TOR نباشند
- سابقه Abuse نداشته باشند
- Risk Score پایینی داشته باشند

---

## ✨ ویژگی‌ها

### 🔍 تحلیل‌های فنی

- ✅ اعتبارسنجی IPv4 و IPv6
- ✅ تشخیص نوع IP (Public/Private/Reserved)
- ✅ طبقه‌بندی IP:
  - Residential
  - Mobile
  - Datacenter/Hosting
  - VPN/Proxy/TOR
- ✅ استخراج اطلاعات جغرافیایی:
  - کشور، شهر، Region
  - ISP و Organization
  - ASN و ASN Name
  - Latitude/Longitude
  - Timezone
- ✅ بررسی Reverse DNS و Hostname
- ✅ تست PTR Records

### 🛡️ بررسی‌های امنیتی

- ✅ Spamhaus DNSBL
- ✅ AbuseIPDB
- ✅ UCEPROTECT
- ✅ SORBS
- ✅ محاسبه Risk Score (0-100)
- ✅ Trust Score
- ✅ Abuse Confidence Score

### 🎯 تشخیص مناسب بودن برای Google

سیستم هوشمند تصمیم‌گیری با:
- قوانین وزنی (Weighted Scoring)
- بررسی چند لایه امنیتی
- تشخیص دلایل رد/قبول
- پیشنهاد نهایی

### 🖥️ رابط‌های کاربری

**CLI (Command Line Interface)**
- خروجی رنگی و خوانا
- پشتیبانی از Batch Analysis
- Export به JSON/TXT/HTML

**GUI (Graphical Dashboard)**
- داشبورد گرافیکی حرفه‌ای
- نمایش نتایج به صورت تب‌بندی شده
- لاگ زنده (Live Logging)
- Export یکپارچه

---

## 🚀 نصب

### پیش‌نیازها

- Python 3.10 یا بالاتر
- pip (Python Package Manager)
- اتصال به اینترنت

### مراحل نصب

#### 1️⃣ دانلود یا Clone پروژه

```bash
git clone https://github.com/yourusername/ip-intelligence-pro.git
cd ip-intelligence-pro
```

یا دستی ساختار زیر را بسازید:

```
ip_intelligence/
├── main.py
├── config.json
├── requirements.txt
├── core/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── ip_validator.py
│   ├── ip_classifier.py
│   ├── geoip.py
│   ├── dns_info.py
│   ├── reputation.py
│   ├── blacklist/
│   │   ├── __init__.py
│   │   ├── spamhaus.py
│   │   ├── abuseipdb.py
│   │   ├── uceprotect.py
│   │   ├── sorbs.py
│   │   └── blacklist_manager.py
│   └── google_clean/
│       ├── __init__.py
│       ├── rules.py
│       ├── scorer.py
│       └── decision.py
├── cli/
│   ├── __init__.py
│   ├── arguments.py
│   ├── formatter.py
│   └── cli_app.py
├── gui/
│   ├── __init__.py
│   └── dashboard.py
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   ├── cache.py
│   ├── helpers.py
│   ├── network.py
│   └── rate_limiter.py
├── data/
│   ├── asn_whitelist.json
│   ├── asn_blacklist.json
│   ├── country_rules.json
│   └── risk_weights.json
├── reports/
│   ├── json/
│   ├── txt/
│   └── html/
└── tests/
    ├── test_validator.py
    └── test_google_clean.py
```

#### 2️⃣ نصب کتابخانه‌ها

```bash
pip install -r requirements.txt
```

لیست کتابخانه‌های مورد نیاز:

```
requests>=2.31.0
dnspython>=2.4.2
ipaddress>=1.0.23
colorama>=0.4.6
rich>=13.7.0
aiohttp>=3.9.1
pydantic>=2.5.3
python-dotenv>=1.0.0
```

#### 3️⃣ پیکربندی API Keys

فایل `config.json` را ویرایش کنید:

```json
{
  "api_keys": {
    "abuseipdb": "YOUR_API_KEY_HERE",
    "ipinfo": "YOUR_TOKEN_HERE",
    "ipqualityscore": "OPTIONAL"
  },
  "cache": {
    "enabled": true,
    "ttl": 3600
  },
  "blacklist_checks": {
    "spamhaus": true,
    "abuseipdb": true,
    "uceprotect": true,
    "sorbs": true
  },
  "google_clean_rules": {
    "max_risk_score": 20,
    "require_residential": true,
    "block_vpn": true,
    "block_proxy": true,
    "block_tor": true,
    "block_datacenter": true,
    "max_abuse_reports": 0
  }
}
```

---

## 🔑 دریافت API Key

### 1. AbuseIPDB (الزامی - رایگان)

1. به https://www.abuseipdb.com/ بروید
2. ثبت‌نام کنید
3. از قسمت **API** کلید دریافت کنید
4. پلن رایگان: 1000 درخواست در روز

### 2. IPInfo (اختیاری - رایگان)

1. به https://ipinfo.io/ بروید
2. ثبت‌نام کنید
3. توکن API دریافت کنید
4. پلن رایگان: 50,000 درخواست در ماه

### 3. IPQualityScore (اختیاری)

1. به https://www.ipqualityscore.com/ بروید
2. ثبت‌نام کنید
3. API key دریافت کنید
4. پلن رایگان: محدود

**توجه**: بدون API key، ابزار همچنان کار می‌کند اما اطلاعات کمتری دریافت می‌کنید.

---

## 📘 استفاده

### حالت CLI

#### تحلیل تک IP

```bash
# تحلیل ساده
python main.py --ip 8.8.8.8

# با بررسی Google
python main.py --ip 8.8.8.8 --google-check

# با Export به JSON
python main.py --ip 8.8.8.8 --google-check --export json

# با خروجی Verbose
python main.py --ip 1.1.1.1 --google-check --verbose
```

#### تحلیل دسته‌ای (Batch)

فایل `ips.txt` بسازید:
```
8.8.8.8
1.1.1.1
208.67.222.222
185.51.76.10
```

سپس اجرا کنید:
```bash
python main.py --file ips.txt --google-check --export html
```

### حالت GUI

```bash
python main.py --gui
```

#### نحوه استفاده از GUI:

1. **IP را وارد کنید** در کادر "IP Address"
2. **Google Suitability را فعال کنید** (پیش‌فرض فعال است)
3. روی **Analyze** کلیک کنید
4. نتایج در **تب‌های مختلف** نمایش داده می‌شود:
   - **Summary**: خلاصه تحلیل
   - **Details**: جزئیات به صورت درختی
   - **Raw Data**: JSON کامل
   - **Logs**: لاگ‌های عملیات
5. برای **Export** روی دکمه Export کلیک کنید

---

## 📊 مثال‌های عملی

### مثال 1: تحلیل Google DNS

```bash
python main.py --ip 8.8.8.8 --google-check
```

**خروجی نمونه:**

```
======================================================================
IP INTELLIGENCE ANALYSIS
======================================================================
Target IP: 8.8.8.8
======================================================================

[VALIDATION]
  ✓ Valid IP Address
  ✓ Version: IPv4
  ✓ Type: Public

[GEOGRAPHIC INFORMATION]
  Country:     United States (US)
  City:        Mountain View
  Region:      California
  Timezone:    America/Los_Angeles
  ISP:         Google LLC
  Org:         Google LLC
  ASN:         AS15169

[DNS INFORMATION]
  Hostname:    dns.google

[IP CLASSIFICATION]
  Connection Type: Premium
  Flags:           Datacenter
  Confidence:      90%

[REPUTATION & SECURITY]
  ✓ Clean - No blacklist entries
  Abuse Score:     0/100
  Trust Score:     100/100
  Risk Level:      Low

======================================================================
[GOOGLE ACCOUNT SUITABILITY]
======================================================================

  ✗ NOT SUITABLE This IP is NOT suitable for Google account creation

  Score:      45/100
  Confidence: High

  ✗ Fail Reasons:
    • Detected as Datacenter/Hosting IP

  ✓ Pass Reasons:
    • Not found in any blacklists
    • Risk score acceptable: 0/100
    • Valid reverse DNS hostname

  Recommendation:
  Not recommended due to: Detected as Datacenter/Hosting IP
```

### مثال 2: تحلیل IP Residential

```bash
python main.py --ip YOUR_HOME_IP --google-check
```

**نتیجه مورد انتظار**: SUITABLE ✅

### مثال 3: Batch Analysis

```bash
# ساخت فایل
echo "8.8.8.8
1.1.1.1
4.2.2.4" > test_ips.txt

# تحلیل
python main.py --file test_ips.txt --google-check --export html
```

فایل HTML در `reports/html/batch_analysis_*.html` ذخیره می‌شود.

---

## 🧪 تست‌ها

```bash
# اجرای تمام تست‌ها
python -m pytest tests/

# تست Validator
python -m pytest tests/test_validator.py

# تست Google Clean
python -m pytest tests/test_google_clean.py
```

یا:

```bash
python -m unittest discover tests
```

---

## 📈 معیارهای ارزیابی Google Clean

### سیستم امتیازدهی (از 100)

| معیار | وزن | شرایط Pass |
|-------|-----|-----------|
| **عدم Blacklist** | 25 | عدم حضور در هیچ DNSBL |
| **Risk Score پایین** | 20 | Abuse Score ≤ 20 |
| **نوع IP** | 20 | Residential یا Mobile |
| **VPN/Proxy** | 15 | عدم تشخیص VPN/Proxy/TOR |
| **DNS معتبر** | 10 | داشتن Reverse DNS |
| **Reputation خوب** | 10 | Trust Score ≥ 70 |

### قوانین رد (Critical Failures)

IP در صورت داشتن **هر یک** از موارد زیر رد می‌شود:

❌ حضور در Blacklist  
❌ VPN یا Proxy بودن  
❌ TOR Exit Node بودن  
❌ Datacenter IP بودن (اگر `require_residential: true`)  
❌ Risk Score بالا (> 20)  

### امتیاز نهایی

- **70-100**: ✅ SUITABLE
- **50-69**: ⚠️ Marginal (نیاز به بررسی بیشتر)
- **0-49**: ❌ NOT SUITABLE

---

## 🔧 پیکربندی پیشرفته

### تنظیم آستانه‌های Google Clean

در `config.json`:

```json
"google_clean_rules": {
  "max_risk_score": 20,           // حداکثر Risk Score مجاز
  "require_residential": true,     // الزام به Residential بودن
  "block_vpn": true,               // رد VPNها
  "block_proxy": true,             // رد Proxyها
  "block_tor": true,               // رد TOR
  "block_datacenter": true,        // رد Datacenterها
  "max_abuse_reports": 0           // حداکثر گزارش Abuse
}
```

### غیرفعال کردن Blacklist خاص

```json
"blacklist_checks": {
  "spamhaus": true,
  "abuseipdb": false,    // غیرفعال
  "uceprotect": true,
  "sorbs": false         // غیرفعال
}
```

### تنظیم Cache

```json
"cache": {
  "enabled": true,
  "ttl": 3600,           // مدت زمان Cache (ثانیه)
  "max_size": 1000       // حداکثر تعداد ورودی
}
```

---

## 📂 ساختار خروجی Export

### JSON Export

```json
{
  "ip": "8.8.8.8",
  "timestamp": "2025-01-15T14:30:00",
  "validation": { ... },
  "geo": { ... },
  "dns": { ... },
  "classification": { ... },
  "reputation": { ... },
  "google_clean": {
    "suitable_for_google": false,
    "score": 45,
    "confidence": "High",
    "pass_reasons": [...],
    "fail_reasons": [...],
    "recommendation": "..."
  }
}
```

### TXT Export

گزارش متنی قابل خواندن با فرمت‌بندی.

### HTML Export

گزارش HTML با استایل و طراحی حرفه‌ای.

---

## 🐛 عیب‌یابی

### مشکل: "API Key not configured"

**حل**: API Key را در `config.json` وارد کنید.

### مشکل: "Timeout error"

**حل**: 
- اتصال اینترنت را بررسی کنید
- Timeout را در کد افزایش دهید
- از VPN استفاده کنید

### مشکل: "Rate limit exceeded"

**حل**:
- صبر کنید تا محدودیت برداشته شود
- از API key premium استفاده کنید
- Cache را فعال کنید

### مشکل: GUI اجرا نمی‌شود

**حل**:
```bash
# نصب Tkinter (اگر ندارید)
# Ubuntu/Debian:
sudo apt-get install python3-tk

# macOS:
brew install python-tk

# Windows: معمولاً با Python نصب می‌شود
```

---

## 🔐 امنیت و حریم خصوصی

- ✅ API Keyها هرگز در لاگ ذخیره نمی‌شوند
- ✅ IP‌ها فقط با سرویس‌های معتبر شیر می‌شوند
- ✅ هیچ داده‌ای بدون اجازه ارسال نمی‌شود
- ✅ Cache در حافظه محلی است

**هشدار**: از این ابزار فقط برای اهداف قانونی استفاده کنید.

---

## 📝 لاگ‌ها

لاگ‌ها در `logs/ip_intelligence.log` ذخیره می‌شوند:

```
2025-01-15 14:30:00 - core.analyzer - INFO - Starting analysis for IP: 8.8.8.8
2025-01-15 14:30:02 - core.geoip - INFO - GeoIP lookup successful
2025-01-15 14:30:03 - core.reputation - INFO - Blacklist check completed
2025-01-15 14:30:04 - core.analyzer - INFO - Analysis completed for IP: 8.8.8.8
```

---

## 🤝 مشارکت

این پروژه Open Source است. برای مشارکت:

1. Fork کنید
2. Branch جدید بسازید (`git checkout -b feature/YourFeature`)
3. Commit کنید (`git commit -m 'Add YourFeature'`)
4. Push کنید (`git push origin feature/YourFeature`)
5. Pull Request ارسال کنید

---

## 📄 مجوز

این پروژه تحت مجوز MIT منتشر شده است.

```
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🆘 پشتیبانی

اگر مشکلی داشتید:

1. ابتدا بخش [عیب‌یابی](#-عیب‌یابی) را بررسی کنید
2. لاگ‌ها را بررسی کنید
3. در GitHub Issues سوال بپرسید

---

## 📚 منابع

- [Spamhaus DNSBL](https://www.spamhaus.org/dnsbl/)
- [AbuseIPDB API](https://docs.abuseipdb.com/)
- [IPInfo Documentation](https://ipinfo.io/developers)
- [DNS RFC](https://www.rfc-editor.org/rfc/rfc1035)

---

## 🎯 نقشه راه (Roadmap)

- [ ] پشتیبانی از MaxMind GeoIP2
- [ ] افزودن DNSBLهای بیشتر
- [ ] پشتیبانی از Shodan API
- [ ] تحلیل ASN پیشرفته
- [ ] ذخیره نتایج در Database
- [ ] API RESTful
- [ ] Docker Support

---

## 📞 تماس

- **Email**: matloubi@hotmail.com
- **GitHub**: [@yourusername](https://github.com/yourusername)
- **Telegram**: @Mehdimatloubi

---

<div align="center">

**ساخته شده با ❤️ در ایران**

⭐ اگر این پروژه به دردتان خورد، حتماً Star بدهید!

</div>