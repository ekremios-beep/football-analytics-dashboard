# ⚽ Football Analytics Dashboard

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.17%2B-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Profesyonel futbol analitik platformu - Modern UI/UX ile gelişmiş oyuncu, takım ve lig analizleri**

[Özellikler](#-özellikler) • [Kurulum](#-kurulum) • [Kullanım](#-kullanım) • [Veri Yapısı](#-veri-yapısı) • [Dokümantasyon](#-dokümantasyon)

</div>

---

## 📋 İçindekiler

- [Proje Hakkında](#-proje-hakkında)
- [Özellikler](#-özellikler)
- [Teknoloji Stack](#-teknoloji-stack)
- [Proje Yapısı](#-proje-yapısı)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Veri Yapısı](#-veri-yapısı)
- [Modüller ve Scriptler](#-modüller-ve-scriptler)
- [Konfigürasyon](#-konfigürasyon)
- [Performans ve Optimizasyon](#-performans-ve-optimizasyon)
- [Troubleshooting](#-troubleshooting)
- [Geliştirme Rehberi](#-geliştirme-rehberi)
- [Roadmap](#-roadmap)
- [Katkıda Bulunma](#-katkıda-bulunma)
- [Lisans](#-lisans)
- [İletişim](#-i̇letişim)

---

## 🎯 Proje Hakkında

**Football Analytics Dashboard**, 2024/25 sezonuna ait futbol oyuncu verilerini analiz etmek için geliştirilmiş, **production-ready** bir web uygulamasıdır. Proje, **hiyerarşik analiz yaklaşımı** (Lig → Takım → Oyuncu) ile kullanıcıya derinlemesine içgörüler sunar.

### 🎨 Tasarım Felsefesi

- **Modern UI/UX**: Glassmorphism efektleri, 3D derinlik, yumuşak animasyonlar
- **Kullanıcı Odaklı**: Sezgisel navigasyon, akıllı filtreleme, hızlı erişim
- **Veri Odaklı**: İstatistiksel doğruluk, görsel zenginlik, karar destek sistemi
- **Performans**: Optimize edilmiş veri yükleme, cache mekanizmaları, lazy loading

### 🏆 Kullanım Senaryoları

- **Scoutlar**: Oyuncu keşfi ve performans karşılaştırması
- **Analistler**: Takım dinamikleri ve taktiksel içgörüler
- **Teknik Direktörler**: Transfer kararları için veri destekli analiz
- **Taraftarlar**: Lig ve takım istatistiklerini keşfetme
- **Araştırmacılar**: Futbol analitiği üzerine akademik çalışmalar

---

## ✨ Özellikler

### 🌍 Lig İstihbaratı (`LİG İSTİHBARATI`)

<details>
<summary><b>Detaylı Özellikler (Tıklayın)</b></summary>

- **Top Performers Dashboard**
  - Seçilebilir metrikler (Gol, Asist, xG, Pas Başarısı, vb.)
  - Dinamik sıralama ve filtreleme
  - Lig genelinde lider oyuncular
  
- **İstatistiksel Dağılım Analizi**
  - İnteraktif histogram grafikleri
  - Box plot ve violin plot desteği
  - Percentile hesaplamaları (25th, 50th, 75th, 90th)
  
- **KPI Kartları**
  - Toplam oyuncu sayısı
  - Ortalama yaş
  - Toplam gol/asist
  - Lig geneli metrik ortalamaları

</details>

### 🏟️ Kulüp Analizi (`KULÜP ANALİZİ`)

<details>
<summary><b>Detaylı Özellikler (Tıklayın)</b></summary>

- **Takım Performans Özeti**
  - Takım bazında toplam istatistikler
  - Oyuncu katkı analizi
  - Pozisyon dağılımı
  
- **Kadro Kompozisyonu**
  - Yaş dağılımı analizi
  - Oynama süresi istatistikleri
  - Pozisyon bazlı metrik karşılaştırmaları
  
- **Oyuncu Katkı Matrisi**
  - Takım içi oyuncu sıralaması
  - Relatif performans göstergeleri
  - Takım ortalamasına göre karşılaştırma

</details>

### 👤 Oyuncu Verileri (`OYUNCU VERİLERİ`)

<details>
<summary><b>Detaylı Özellikler (Tıklayın)</b></summary>

- **Kapsamlı Oyuncu Profilleri**
  - 1000+ oyuncu detaylı istatistikleri
  - 50+ farklı performans metriği
  - Sezon bazlı karşılaştırmalar
  
- **Performans Preset'leri**
  - **Hücum**: Gol, Asist, xG, Şut, SoT
  - **Savunma**: Müdahale, Top Kesme, Blok, Temizleme
  - **Yaratıcılık**: Key Pass, xAG, Final 1/3 Pas, PPA
  - **Oyun Kurma**: Pas Başarısı, Progressive Pass, Carry
  
- **Görsel Analiz Araçları**
  - Radar (Spider) Charts - Çok boyutlu karşılaştırma
  - Percentile Rankings - Lig ortalamasına göre konumlandırma
  - Trend grafikleri - Sezonluk performans eğilimleri
  
- **Akıllı Filtreleme**
  - Pozisyon bazlı filtreleme (Savunma, Orta Saha, Forvet, Kaleci)
  - Minimum dakika eşiği (veri kalitesi için)
  - Çoklu oyuncu seçimi ve karşılaştırma

</details>

### 🎨 Premium UI/UX Özellikleri

- **Glassmorphism Design**: Şeffaf paneller, blur efektleri, derinlik hissi
- **3D Efektler**: Gölgeler, yükseklik katmanları, hover animasyonları
- **Modern Tipografi**: Inter/Roboto font ailesi, okunabilir hiyerarşi
- **Renk Paleti**: Koyu tema (#0f1419), Emerald accent (#10b981), Soft grays
- **Mikro-İnteraksiyonlar**: Smooth transitions, hover effects, focus states
- **Responsive Layout**: Desktop ve tablet uyumlu tasarım

---

## 🛠️ Teknoloji Stack

### Core Framework
| Teknoloji | Versiyon | Kullanım Amacı |
|-----------|----------|----------------|
| **Python** | 3.8+ | Ana programlama dili |
| **Streamlit** | 1.28+ | Web uygulama framework'ü |
| **Pandas** | 2.0+ | Veri manipülasyonu ve analizi |
| **NumPy** | 1.24+ | Numerik hesaplamalar |
| **Plotly** | 5.17+ | İnteraktif görselleştirmeler |

### Veri İşleme Pipeline
```
CSV Files → Pandas DataFrame → Data Cleaning → Feature Engineering → Caching → UI Rendering
```

### UI/UX Stack
- **CSS3**: Custom styling, animations, glassmorphism
- **HTML5**: Semantic markup (via Streamlit components)
- **JavaScript**: Minimal (Streamlit handles most interactions)

---

## 📁 Proje Yapısı

```
FOOTBALL-ANALYTICS-DASHBOARD/
│
├── 📂 data/                          # Veri klasörü
│   ├── 📂 processed/                 # İşlenmiş/temizlenmiş veriler
│   │   ├── all_leagues_team_with_stadium_2024_25.csv
│   │   ├── bundesliga_clubs_2024_25.csv
│   │   ├── la_liga_clubs_2024_25.csv
│   │   ├── ligue_1_clubs_2024_25.csv
│   │   ├── premier_league_clubs_2024_25.csv
│   │   ├── serie_a_clubs_2024_25.csv
│   │   └── team_summary_2024_25.csv
│   │
│   └── 📂 raw/                       # Ham veri dosyaları
│       ├── players_data_light-2024_2025.csv  # Hafif veri seti (hızlı yükleme)
│       └── players_data-2024_2025.csv        # Tam veri seti (detaylı analiz)
│
├── 📂 notebooks/                     # Jupyter Notebook'lar
│   └── exploration.ipynb             # Veri keşfi ve EDA
│
├── 📂 src/                           # Kaynak kod
│   ├── analysis.py                   # Analiz fonksiyonları
│   ├── app.py                        # Ana Streamlit uygulaması ⭐
│   ├── check_csvs.py                 # CSV doğrulama scripti
│   ├── scraping_bundesliga.py        # Bundesliga veri scraping
│   ├── scraping_la_liga.py           # La Liga veri scraping
│   ├── scraping_ligue_1.py           # Ligue 1 veri scraping
│   ├── scraping_premier_league.py    # Premier League veri scraping
│   └── scraping_serie_a.py           # Serie A veri scraping
│
├── .gitignore                        # Git ignore kuralları
├── LICENSE                           # MIT Lisansı
├── README.md                         # Bu dosya
└── requirements.txt                  # Python bağımlılıkları
```

### 📄 Dosya Açıklamaları

#### Ana Uygulama
- **`src/app.py`**: Streamlit dashboard'un ana dosyası. Tüm UI bileşenleri, veri yükleme, filtreleme ve görselleştirme mantığı burada.

#### Veri Scraping Modülleri
- **`src/scraping_*.py`**: Her bir Avrupa ligi için özel web scraping scriptleri. FBref, Transfermarkt gibi kaynaklardan veri çeker.

#### Analiz Modülleri
- **`src/analysis.py`**: İstatistiksel hesaplamalar, metrik türetme, aggregation fonksiyonları.

#### Utility Scripts
- **`src/check_csvs.py`**: CSV dosyalarının bütünlüğünü kontrol eder (eksik kolon, veri tipi hataları, vb.).

#### Veri Katmanları
- **`data/raw/`**: Orijinal, işlenmemiş veriler (scraping çıktıları veya manuel yüklemeler)
- **`data/processed/`**: Temizlenmiş, normalize edilmiş, analiz için hazır veriler

---

## 🚀 Kurulum

### Ön Gereksinimler

- **Python 3.8 veya üzeri** ([İndir](https://www.python.org/downloads/))
- **pip** (Python ile birlikte gelir)
- **Git** (opsiyonel, repo klonlamak için)

### Adım 1: Projeyi İndirin

**Git ile:**
```bash
git clone https://github.com/ekremios-beep/football-analytics-dashboard.git
cd football-analytics-dashboard
```

**Manuel indirme:**
- GitHub'dan ZIP olarak indirin
- Klasörü açın ve terminal/cmd ile içine girin

### Adım 2: Virtual Environment Oluşturun (Önerilir)

**Windows (PowerShell):**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

> **Not**: Virtual environment kullanmak, sistem Python'unuzu kirletmez ve bağımlılık çakışmalarını önler.

### Adım 3: Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
```

**Beklenen çıktı:**
```
Successfully installed streamlit-1.28.0 pandas-2.0.3 numpy-1.24.4 plotly-5.17.0 ...
```

### Adım 4: Veri Dosyalarını Kontrol Edin

Aşağıdaki dosyaların mevcut olduğundan emin olun:
```bash
data/raw/players_data_light-2024_2025.csv
data/raw/players_data-2024_2025.csv
```

> **Veri yoksa**: Kendi CSV dosyalarınızı bu klasöre ekleyin veya scraping scriptlerini çalıştırın.

---

## 💻 Kullanım

### Uygulamayı Başlatma

Proje kök dizininde:

```bash
streamlit run src/app.py
```

**Başarılı başlatma çıktısı:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.1.x:8501
```

### Tarayıcıda Açma

Otomatik olarak açılmazsa, tarayıcınızda şu adresi ziyaret edin:
```
http://localhost:8501
```

### Farklı Port Kullanma

```bash
streamlit run src/app.py --server.port 8080
```

### Headless Mod (Sunucu Deployment)

```bash
streamlit run src/app.py --server.headless true
```

### Geliştirme Modu (Auto-reload)

```bash
streamlit run src/app.py --server.runOnSave true
```

---

## 📊 Veri Yapısı

### CSV Dosya Formatı

#### `players_data_light-2024_2025.csv`
Hafif veri seti - Hızlı yükleme ve genel bakış için optimize edilmiş.

**Temel Kolonlar:**
```
Player, Nation, Pos, Squad, Comp, Age, Born, MP, Starts, Min, 90s,
Gls, Ast, G+A, G-PK, PK, PKatt, CrdY, CrdR, xG, npxG, xAG, npxG+xAG,
PrgC, PrgP, PrgR, Sh, SoT, SoT%, Dist, Cmp, Att, Cmp%, TotDist, PrgDist,
KP, 1/3, PPA, CrsPA, Tkl, TklW, Int, Blocks, Clr, Touches, Carries, ...
```

#### `players_data-2024_2025.csv`
Tam veri seti - Detaylı analiz için tüm metrikler.

**Ek Kolonlar:**
```
+ Gelişmiş şut metrikleri (FK, PK detayları, xG breakdown)
+ Pas tipleri (Live, Dead, Through Balls, Switches, Crosses)
+ Savunma detayları (Tkl%, Def 3rd, Mid 3rd, Att 3rd)
+ Yaratıcılık metrikleri (SCA, GCA, PassLive, PassDead, TO, Sh, Fld, Def)
+ Possession metrikleri (Touches breakdown, Dribble success, Carry distance)
```

### Veri Kaynakları

Bu dashboard aşağıdaki kaynaklardan elde edilen verilerle uyumludur:

- **FBref** ([fbref.com](https://fbref.com/)) - StatsBomb powered
- **Transfermarkt** - Takım ve oyuncu bilgileri
- **Wyscout** - Gelişmiş metrikler
- **Custom Scraping** - `src/scraping_*.py` scriptleri

### Veri Kalitesi Standartları

✅ **Gereksinimler:**
- Oyuncu isimleri benzersiz olmalı (veya `Player + Squad` kombinasyonu)
- Minimum 90 dakika oynamış oyuncular (filtrelenebilir)
- Eksik değerler: numerik kolonlarda `0` ile doldurulur
- Encoding: UTF-8

⚠️ **Bilinen Sınırlamalar:**
- Veri 2024/25 sezonu ile sınırlıdır
- Bazı liglerde eksik metrikler olabilir
- xG/xAG değerleri model bazlı tahminlerdir

---

## 🔧 Modüller ve Scriptler

### 1. Ana Uygulama (`src/app.py`)

**Fonksiyonlar:**

```python
def load_data() -> pd.DataFrame:
    """
    CSV dosyalarını yükler ve cache'ler.
    Returns: Temizlenmiş DataFrame
    """

def kpi_grid(metrics: dict):
    """
    KPI kartlarını grid layout ile render eder.
    Args: metrics - {label: value} dictionary
    """

def floating_panel(title: str, content: callable):
    """
    Glassmorphism panel bileşeni.
    Args: title, content render fonksiyonu
    """
```

**Kullanım:**
```python
# Veri yükleme
df = load_data()

# Filtreleme
filtered_df = df[df['Min'] >= min_minutes]

# Görselleştirme
fig = px.bar(filtered_df, x='Player', y='Gls')
st.plotly_chart(fig)
```

### 2. Scraping Modülleri

Her bir script (`scraping_*.py`) şu yapıyı takip eder:

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_league_data(season: str) -> pd.DataFrame:
    """
    Belirtilen sezon için lig verilerini çeker.
    """
    # Web scraping logic
    # Data cleaning
    # Return DataFrame

if __name__ == "__main__":
    df = scrape_league_data("2024-2025")
    df.to_csv("data/processed/league_data.csv", index=False)
```

**Çalıştırma:**
```bash
python src/scraping_premier_league.py
```

### 3. Analiz Modülü (`src/analysis.py`)

**Örnek Fonksiyonlar:**

```python
def calculate_percentile(value: float, series: pd.Series) -> float:
    """Percentile hesaplama"""
    return (series < value).sum() / len(series) * 100

def normalize_metrics(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Min-Max normalizasyon"""
    return (df[columns] - df[columns].min()) / (df[columns].max() - df[columns].min())

def aggregate_team_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Takım bazında aggregation"""
    return df.groupby('Squad').agg({
        'Gls': 'sum',
        'Ast': 'sum',
        'xG': 'sum'
    })
```

---

## ⚙️ Konfigürasyon

### Streamlit Ayarları

`.streamlit/config.toml` dosyası oluşturun:

```toml
[theme]
primaryColor = "#10b981"           # Emerald green
backgroundColor = "#0f1419"        # Dark navy
secondaryBackgroundColor = "#1a1d23"
textColor = "#ffffff"
font = "sans serif"

[server]
port = 8501
headless = false
enableCORS = false
maxUploadSize = 200

[browser]
gatherUsageStats = false
serverAddress = "localhost"

[runner]
magicEnabled = true
fastReruns = true
```

### Environment Variables

`.env` dosyası (opsiyonel):

```bash
# Veri yolları
DATA_PATH=./data/raw/
PROCESSED_PATH=./data/processed/

# Cache ayarları
CACHE_TTL=3600

# API keys (scraping için)
FBREF_API_KEY=your_key_here
```

### Secrets Yönetimi

`.streamlit/secrets.toml` (GİT'E EKLEMEYİN!):

```toml
[api]
fbref_key = "your_secret_key"
transfermarkt_token = "your_token"
```

**Kullanım:**
```python
import streamlit as st
api_key = st.secrets["api"]["fbref_key"]
```

---

## ⚡ Performans ve Optimizasyon

### Cache Stratejisi

```python
@st.cache_data(ttl=3600)  # 1 saat cache
def load_data():
    return pd.read_csv("data/raw/players_data_light-2024_2025.csv")

@st.cache_resource
def create_plotly_figure(df):
    return px.scatter(df, x='xG', y='Gls')
```

### Performans Metrikleri

| İşlem | Süre (avg) | Dataset Boyutu |
|-------|-----------|----------------|
| İlk Yükleme | ~2.5s | 1000+ oyuncu |
| Filtre Güncelleme | ~0.3s | Herhangi |
| Grafik Render | ~0.5s | 50 oyuncu |
| View Değiştirme | ~0.1s | Cache'li |

### Optimizasyon İpuçları

1. **Büyük Veri Setleri İçin:**
   ```python
   # Sadece gerekli kolonları yükle
   df = pd.read_csv("data.csv", usecols=['Player', 'Gls', 'Ast'])
   
   # Parquet formatı kullan (daha hızlı)
   df.to_parquet("data.parquet")
   df = pd.read_parquet("data.parquet")
   ```

2. **Plotly Optimizasyonu:**
   ```python
   # Veri noktası sayısını sınırla
   fig.update_traces(marker=dict(size=5))
   
   # Animasyonları devre dışı bırak
   fig.update_layout(transition_duration=0)
   ```

3. **Streamlit Optimizasyonu:**
   ```python
   # Session state kullan
   if 'data' not in st.session_state:
       st.session_state.data = load_data()
   ```

---

## 🐛 Troubleshooting

### Sık Karşılaşılan Hatalar

#### 1. FileNotFoundError: CSV bulunamadı

**Hata:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'players_data_light-2024_2025.csv'
```

**Çözüm:**
```bash
# Dosya yolunu kontrol et
ls data/raw/

# Doğru dizinden çalıştır
cd /path/to/football-analytics-dashboard
streamlit run src/app.py
```

#### 2. ModuleNotFoundError: Paket bulunamadı

**Hata:**
```
ModuleNotFoundError: No module named 'plotly'
```

**Çözüm:**
```bash
# Virtual environment aktif mi kontrol et
which python  # Unix/Mac
where python  # Windows

# Bağımlılıkları yeniden yükle
pip install -r requirements.txt --upgrade
```

#### 3. Port Çakışması

**Hata:**
```
OSError: [Errno 98] Address already in use
```

**Çözüm:**
```bash
# Mevcut Streamlit process'ini öldür
pkill -f streamlit  # Unix/Mac
taskkill /F /IM streamlit.exe  # Windows

# Veya farklı port kullan
streamlit run src/app.py --server.port 8502
```

#### 4. Encoding Hatası

**Hata:**
```
UnicodeDecodeError: 'utf-8' codec can't decode byte
```

**Çözüm:**
```python
# CSV okurken encoding belirt
df = pd.read_csv("data.csv", encoding='latin-1')
# veya
df = pd.read_csv("data.csv", encoding='iso-8859-1')
```

#### 5. Memory Error (Büyük Veri Setleri)

**Çözüm:**
```python
# Chunk'lar halinde oku
chunks = pd.read_csv("data.csv", chunksize=10000)
df = pd.concat([chunk for chunk in chunks])

# Veya dtype optimize et
df = pd.read_csv("data.csv", dtype={'Age': 'int8', 'Gls': 'int16'})
```

### Debug Modu

```bash
# Detaylı log için
streamlit run src/app.py --logger.level=debug

# Python debug
python -m pdb src/app.py
```

---

## 👨‍💻 Geliştirme Rehberi

### Kod Standartları

**PEP 8 Uyumluluğu:**
```python
# İyi örnek
def calculate_player_efficiency(goals: int, assists: int, minutes: int) -> float:
    """
    Oyuncu verimliliğini hesaplar.
    
    Args:
        goals: Toplam gol sayısı
        assists: Toplam asist sayısı
        minutes: Oynanan dakika
        
    Returns:
        Verimlilik skoru (0-100 arası)
    """
    if minutes == 0:
        return 0.0
    return ((goals + assists) / minutes) * 90
```

### Yeni Özellik Ekleme

1. **Branch oluştur:**
   ```bash
   git checkout -b feature/new-analysis-module
   ```

2. **Kod yaz ve test et:**
   ```python
   # src/new_module.py
   def new_feature():
       pass
   
   # Test
   if __name__ == "__main__":
       new_feature()
   ```

3. **Commit ve push:**
   ```bash
   git add .
   git commit -m "feat: Add new analysis module for player clustering"
   git push origin feature/new-analysis-module
   ```

### Testing (Gelecek Özellik)

```python
# tests/test_analysis.py
import pytest
from src.analysis import calculate_percentile

def test_percentile_calculation():
    series = pd.Series([1, 2, 3, 4, 5])
    assert calculate_percentile(3, series) == 40.0
```

**Çalıştırma:**
```bash
pytest tests/
```

### Dokümantasyon Güncelleme

Yeni özellik eklerken:
- README.md'yi güncelle
- Docstring'leri ekle
- Örnek kullanım göster

---

## 🗺️ Roadmap

### Version 1.0 (Mevcut) ✅
- [x] Temel dashboard yapısı
- [x] Lig/Takım/Oyuncu hiyerarşisi
- [x] Modern UI/UX (glassmorphism)
- [x] Plotly görselleştirmeleri
- [x] Pozisyon bazlı filtreleme
- [x] KPI kartları ve metrik presetleri

### Version 1.5 (Kısa Vadeli) 🚧
- [ ] Radar chart iyileştirmeleri
- [ ] Percentile scoring sistemi
- [ ] Oyuncu karşılaştırma modu (side-by-side)
- [ ] Export fonksiyonu (PDF/CSV)
- [ ] Dark/Light tema toggle
- [ ] Türkçe/İngilizce dil desteği

### Version 2.0 (Orta Vadeli) 📅
- [ ] Machine Learning entegrasyonu
  - Oyuncu benzerlik analizi (clustering)
  - Performans tahmini (regression)
  - Anomali tespiti
- [ ] Çok sezonlu trend analizi
- [ ] Video analiz entegrasyonu
- [ ] API endpoint'leri (REST API)
- [ ] Kullanıcı hesapları ve kayıtlı dashboardlar
- [ ] Real-time veri güncellemeleri

### Version 3.0 (Uzun Vadeli) 🔮
- [ ] Mobil uygulama (React Native)
- [ ] Sosyal özellikler (paylaşım, yorum)
- [ ] Özel metrik builder
- [ ] Takım karşılaştırma modu
- [ ] Taktiksel analiz modülü (formation, heatmap)
- [ ] Blockchain tabanlı veri doğrulama

---

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen aşağıdaki adımları takip edin:

### 1. Fork ve Clone

```bash
# Fork butonuna tıklayın (GitHub'da)
git clone https://github.com/YOUR_USERNAME/football-analytics-dashboard.git
cd football-analytics-dashboard
```

### 2. Branch Oluşturun

```bash
git checkout -b feature/amazing-feature
```

### 3. Değişikliklerinizi Yapın

- Kod yazın
- Test edin
- Dokümante edin

### 4. Commit ve Push

```bash
git add .
git commit -m "feat: Add amazing feature"
git push origin feature/amazing-feature
```

### 5. Pull Request Açın

GitHub'da "New Pull Request" butonuna tıklayın ve şu bilgileri ekleyin:
- Değişiklik açıklaması
- İlgili issue numarası (varsa)
- Ekran görüntüleri (UI değişiklikleri için)

### Commit Mesaj Formatı

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Tipler:**
- `feat`: Yeni özellik
- `fix`: Bug düzeltmesi
- `docs`: Dokümantasyon
- `style`: Kod formatı
- `refactor`: Kod yeniden yapılandırma
- `test`: Test ekleme
- `chore`: Bakım işleri

**Örnek:**
```
feat(analysis): Add player clustering algorithm

Implemented K-means clustering for finding similar players
based on performance metrics. Includes visualization with
PCA dimensionality reduction.

Closes #42
```

---

## 📄 Lisans

Bu proje **MIT License** ile lisanslanmıştır.

```
MIT License

Copyright (c) 2024-2026 Ekrem Ali Palavar

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**Üçüncü Taraf Lisansları:**
- Streamlit (Apache 2.0)
- Pandas (BSD 3-Clause)
- NumPy (BSD 3-Clause)
- Plotly (MIT)

**Veri Atıfları:**
- FBref (Sports Reference LLC)
- StatsBomb (Veri sağlayıcı)

---

## 📞 İletişim

### Proje Sahibi

**Ekrem Ali Palavar**

- 📧 Email: [ekremali283@gmail.com](mailto:ekremali283@gmail.com)
- 🐙 GitHub: [@ekremios-beep](https://github.com/ekremios-beep)


### Destek ve Sorular

- **Bug Raporları**: [GitHub Issues](https://github.com/ekremios-beep/football-analytics-dashboard/issues)
- **Özellik İstekleri**: [GitHub Discussions](https://github.com/ekremios-beep/football-analytics-dashboard/discussions)
- **Email Desteği**: ekremali283@gmail.com

### Topluluk

- **Discord**: [Sunucuya Katıl](#) *(gelecek)*
- **Slack**: [Workspace'e Katıl](#) *(gelecek)*

---

## 🙏 Teşekkürler

Bu projeyi mümkün kılan kişi ve kuruluşlara teşekkürler:

- **FBref & StatsBomb**: Kapsamlı futbol verileri için
- **Streamlit Team**: Harika framework için
- **Plotly**: İnteraktif görselleştirme araçları için
- **Open Source Community**: İlham ve destek için

---

## 📊 Proje İstatistikleri

![GitHub stars](https://img.shields.io/github/stars/ekremios-beep/football-analytics-dashboard?style=social)
![GitHub forks](https://img.shields.io/github/forks/ekremios-beep/football-analytics-dashboard?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/ekremios-beep/football-analytics-dashboard?style=social)

![GitHub issues](https://img.shields.io/github/issues/ekremios-beep/football-analytics-dashboard)
![GitHub pull requests](https://img.shields.io/github/issues-pr/ekremios-beep/football-analytics-dashboard)
![GitHub last commit](https://img.shields.io/github/last-commit/ekremios-beep/football-analytics-dashboard)

---
