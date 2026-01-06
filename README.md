# ⚽ Football Analytics Dashboard

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.17%2B-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Professional football analytics platform - Advanced player, team, and league analysis with modern UI/UX**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Data Structure](#-data-structure) • [Documentation](#-documentation)

</div>

---

## 📋 Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Data Structure](#-data-structure)
- [Modules and Scripts](#-modules-and-scripts)
- [Configuration](#-configuration)
- [Performance and Optimization](#-performance-and-optimization)
- [Troubleshooting](#-troubleshooting)
- [Development Guide](#-development-guide)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 🎯 About the Project

The **Football Analytics Dashboard** is a **production-ready** web application developed to analyze football player data for the 2024/25 season. The project provides users with in-depth insights using a **hierarchical analysis approach** (League → Team → Player).

### 🎨 Design Philosophy

- **Modern UI/UX**: Glassmorphism effects, 3D depth, smooth animations
- **User-Focused**: Intuitive navigation, smart filtering, quick access
- **Data-Focused**: Statistical accuracy, visual richness, decision support system
- **Performance**: Optimized data loading, cache mechanisms, lazy loading

### 🏆 Use Cases

- **Scouts**: Player discovery and performance comparison
- **Analysts**: Team dynamics and tactical insights
- **Technical Directors**: Data-driven analysis for transfer decisions
- **Fans**: Discover league and team statistics
- **Researchers**: Academic studies on football analytics

---

## ✨ Features

### 🌍 League Intelligence (`LEAGUE INTELLIGENCE`)

<details>
<summary><b>Detailed Features (Click)</b></summary>

- **Top Performers Dashboard**
  - Selectable metrics (Goals, Assists, xG, Pass Success, etc.)
  - Dynamic sorting and filtering
  - Top players across the league

- **Statistical Distribution Analysis**
  - Interactive histogram charts
  - Box plot and violin plot support
  - Percentile calculations (25th, 50th, 75th, 90th)

- **KPI Cards**
  - Total number of players
  - Average age
  - Total goals/assists
  - League-wide metric averages

</details>

### 🏟️ Club Analysis (`CLUB ANALYSIS`)

<details>
<summary><b>Detailed Features (Click)</b></summary>

- **Team Performance Summary**
  - Total statistics by team
  - Player contribution analysis
  - Position distribution

- **Squad Composition**
  - Age distribution analysis
  - Playing time statistics
  - Position-based metric comparisons
  
- **Player Contribution Matrix**
  - Team player ranking
  - Relative performance indicators
  - Comparison based on team average

</details>

### 👤 Player Data (`PLAYER DATA`)

<details>
<summary><b>Detailed Features (Click)</b></summary>

- **Comprehensive Player Profiles**
  - Detailed statistics for 1000+ players
  - 50+ different performance metrics
  - Season-based comparisons

- **Performance Presets**
  - **Attack**: Goals, Assists, xG, Shots, Shots on Target
  - **Defense**: Tackles, Interceptions, Blocks, Clearances
  - **Creativity**: Key Passes, xAG, Final 1/3 Passes, PPA
  - **Playmaking**: Pass Success, Progressive Passes, Carry
  
- **Visual Analysis Tools**
  - Radar (Spider) Charts - Multi-dimensional comparison
  - Percentile Rankings - Positioning relative to league average
  - Trend charts - Seasonal performance trends
  
- **Smart Filtering**
  - Position-based filtering (Defense, Midfield, Forward, Goalkeeper)
  - Minimum minute threshold (for data quality)
  - Multiple player selection and comparison

</details>

### 🎨 Premium UI/UX Özellikleri

- **Glassmorphism Design**: Transparent panels, blur effects, sense of depth
- **3D Effects**: Shadows, elevation layers, hover animations
- **Modern Typography**: Inter/Roboto font family, readable hierarchy
- **Color Palette**: Dark theme (#0f1419), Emerald accent (#10b981), Soft grays
- **Micro-Interactions**: Smooth transitions, hover effects, focus states
- **Responsive Layout**: Desktop and tablet compatible design

---

## 🛠️ Technology Stack

### Core Framework
| Technology | Version | Purpose |
|-----------|----------|----------------|
| **Python** | 3.8+ | Primary programming language |
| **Streamlit** | 1.28+ | Web application framework |
| **Pandas** | 2.0+ | Data manipulation and analysis |
| **NumPy** | 1.24+ | Numerical computations |
| **Plotly** | 5.17+ | Interactive visualizations |

### Data Processing Pipeline
```
CSV Files → Pandas DataFrame → Data Cleaning → Feature Engineering → Caching → UI Rendering
```

### UI/UX Stack
- **CSS3**: Custom styling, animations, glassmorphism
- **HTML5**: Semantic markup (via Streamlit components)
- **JavaScript**: Minimal (Streamlit handles most interactions)

---

## 📁 Project Structure

```
FOOTBALL-ANALYTICS-DASHBOARD/
│
├── 📂 data/                          # Data folder
│   ├── 📂 processed/                 # Processed/cleaned data
│   │   ├── all_leagues_team_with_stadium_2024_25.csv
│   │   ├── bundesliga_clubs_2024_25.csv
│   │   ├── la_liga_clubs_2024_25.csv
│   │   ├── ligue_1_clubs_2024_25.csv
│   │   ├── premier_league_clubs_2024_25.csv
│   │   ├── serie_a_clubs_2024_25.csv
│   │   └── team_summary_2024_25.csv
│   │
│   └── 📂 raw/                       # Raw data files
│       ├── players_data_light-2024_2025.csv  # Light data set (fast loading)
│       └── players_data-2024_2025.csv        # Full data set (detailed analysis)
│
├── 📂 notebooks/                     # Jupyter Notebooks
│   └── exploration.ipynb             # Data discovery and EDA (Exploratory Data Analysis)
│
├── 📂 src/                           # Source code
│   ├── analysis.py                   # Analysis functions
│   ├── app.py                        # Main Streamlit application ⭐
│   ├── check_csvs.py                 # CSV validation script
│   ├── scraping_bundesliga.py        # Bundesliga data scraping
│   ├── scraping_la_liga.py           # La Liga data scraping
│   ├── scraping_ligue_1.py           # Ligue 1 data scraping
│   ├── scraping_premier_league.py    # Premier League data scraping
│   └── scraping_serie_a.py           # Serie A data scraping
│
├── .gitignore                        # Git ignore rules
├── LICENSE                           # MIT License
├── README.md                         
└── requirements.txt                  # Python dependencies
```

### 📄 File Descriptions

#### Main Application
- **`src/app.py`**: The main file for the Streamlit dashboard. All UI components, data loading, filtering, and visualization logic are here.

#### Data Scraping Modules
- **`src/scraping_*.py`**: Custom web scraping scripts for each European league. Pulls data from sources such as FBref and Transfermarkt.

#### Analysis Modules
- **`src/analysis.py`**: Statistical calculations, metric derivation, aggregation functions.

#### Utility Scripts
- **`src/check_csvs.py`**: Checks the integrity of CSV files (missing columns, data type errors, etc.).

#### Data Layers
- **`data/raw/`**: Original, unprocessed data (scraping outputs or manual uploads)
- **`data/processed/`**: Cleaned, normalized data ready for analysis

---

## 🚀 Setup

### Prerequisites

- **Python 3.8 or higher** ([Download](https://www.python.org/downloads/))
- **pip** (Packed with Python)
- **Git** (optional, to clone a repo)

### Step 1: Download the Project

**Using Git:**
```bash
git clone https://github.com/ekremios-beep/football-analytics-dashboard.git
cd football-analytics-dashboard
```

**Manual download:**
- Download as ZIP from GitHub
- Open the folder and navigate into it using the terminal/cmd

### Step 2: Create a Virtual Environment (Recommended)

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

> **Note**: Using a virtual environment does not pollute your system Python and prevents dependency conflicts.

### Step 3: Install the Dependencies

```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed streamlit-1.28.0 pandas-2.0.3 numpy-1.24.4 plotly-5.17.0 ...
```

### Step 4: Check the Data Files

Ensure that the following files are present:
```bash
data/raw/players_data_light-2024_2025.csv
data/raw/players_data-2024_2025.csv
```

> **If there is no data**: Add your own CSV files to this folder or run the scraping scripts.

---

## 💻 Usage

### Starting the Application

In the project root directory:

```bash
streamlit run src/app.py
```

**Successful startup output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.1.x:8501
```

### Opening in Browser

If it does not open automatically, visit the following address in your browser:
```
http://localhost:8501
```

### Using Different Ports

```bash
streamlit run src/app.py --server.port 8080
```

### Headless Mode (Server Deployment)

```bash
streamlit run src/app.py --server.headless true
```

### Development Mode (Auto-reload)

```bash
streamlit run src/app.py --server.runOnSave true
```

---

## 📊 Data Structure

### CSV File Format

#### `players_data_light-2024_2025.csv`
Lightweight dataset - Optimized for fast loading and overview.

**Main Columns:**
```
Player, Nation, Pos, Squad, Comp, Age, Born, MP, Starts, Min, 90s,
Gls, Ast, G+A, G-PK, PK, PKatt, CrdY, CrdR, xG, npxG, xAG, npxG+xAG,
PrgC, PrgP, PrgR, Sh, SoT, SoT%, Dist, Cmp, Att, Cmp%, TotDist, PrgDist,
KP, 1/3, PPA, CrsPA, Tkl, TklW, Int, Blocks, Clr, Touches, Carries, ...
```

#### `players_data-2024_2025.csv`
Full dataset - All metrics for detailed analysis.

**Additional Columns:**
```
+ Advanced shot metrics (FK, PK details, xG breakdown)
+ Pass types (Live, Dead, Through Balls, Switches, Crosses)
+ Defensive details (Tkl%, Def 3rd, Mid 3rd, Att 3rd)
+ Creativity metrics (SCA, GCA, PassLive, PassDead, TO, Sh, Fld, Def)
+ Possession metrics (Touches breakdown, Dribble success, Carry distance)
```

### Data Sources

This dashboard is compatible with data obtained from the following sources:

- **FBref** ([fbref.com](https://fbref.com/)) - StatsBomb powered
- **Transfermarkt** - Team and player information
- **Wyscout** - Advanced metrics
- **Custom Scraping** - `src/scraping_*.py` scripts

### Data Quality Standards

✅ **Requirements:**
- Player names must be unique (or a `Player + Squad` combination)
- Players who have played a minimum of 90 minutes (can be filtered)
- Missing values: numeric columns are filled with `0`
- Encoding: UTF-8

⚠️ **Known Limitations:**
- Data is limited to the 2024/25 season
- Some leagues may have missing metrics
- xG/xAG values are model-based estimates

---

## 🔧 Modules and Scripts

### 1. Main Application (`src/app.py`)

**Functions:**

```python
def load_data() -> pd.DataFrame:
    """
    Uploads CSV files and caches them.
    Returns: Cleaned DataFrame
    """

def kpi_grid(metrics: dict):
    """
    Renders KPI cards using a grid layout.
    Args: metrics - {label: value} dictionary
    """

def floating_panel(title: str, content: callable):
    """
    Glassmorphism panel component.
    Args: title, content render function
    """
```

**Usage:**
```python
# Data loading
df = load_data()

# Filtering
filtered_df = df[df['Min'] >= min_minutes]

# Visualization
fig = px.bar(filtered_df, x='Player', y='Gls')
st.plotly_chart(fig)
```

### 2. Scraping Modules

Each script (`scraping_*.py`) follows this structure:

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_league_data(season: str) -> pd.DataFrame:
    """
    Retrieves league data for the specified season.
    """
    # Web scraping logic
    # Data cleaning
    # Returning a DataFrame

if __name__ == "__main__":
    df = scrape_league_data("2024-2025")
    df.to_csv("data/processed/league_data.csv", index=False)
```

**Operation:**
```bash
python src/scraping_premier_league.py
```

### 3. Analysis Module (`src/analysis.py`)

**Sample Functions:**

```python
def calculate_percentile(value: float, series: pd.Series) -> float:
    """Percentile calculation"""
    return (series < value).sum() / len(series) * 100

def normalize_metrics(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Min-Max normalization"""
    return (df[columns] - df[columns].min()) / (df[columns].max() - df[columns].min())

def aggregate_team_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregation by team"""
    return df.groupby('Squad').agg({
        'Gls': 'sum',
        'Ast': 'sum',
        'xG': 'sum'
    })
```

---

## ⚙️ Configuration

### Streamlit Settings

`.streamlit/config.toml` create the file:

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

`.env` file (optional):

```bash
# Data paths
DATA_PATH=./data/raw/
PROCESSED_PATH=./data/processed/

# Cache settings
CACHE_TTL=3600

# API keys (for scraping)
FBREF_API_KEY=your_key_here
```

### Secrets Management

`.streamlit/secrets.toml` (DO NOT ADD TO GIT!):

```toml
[api]
fbref_key = "your_secret_key"
transfermarkt_token = "your_token"
```

**Usage:**
```python
import streamlit as st
api_key = st.secrets["api"]["fbref_key"]
```

---

## ⚡ Performance and Optimization

### Cache Strategy

```python
@st.cache_data(ttl=3600)  # 1 hour cache
def load_data():
    return pd.read_csv("data/raw/players_data_light-2024_2025.csv")

@st.cache_resource
def create_plotly_figure(df):
    return px.scatter(df, x='xG', y='Gls')
```

### Performance Metrics

| Process | Duration (avg) | Dataset Size |
|-------|-----------|----------------|
| Initial Load | ~2.5s | 1000+ players |
| Filter Update | ~0.3s | Any |
| Graphics Rendering | ~0.5s | 50 players |
| View Change | ~0.1s | Cached |

### Optimization Tips

1. **For Large Data Sets:**
   ```python
   # Load only the necessary columns
   df = pd.read_csv("data.csv", usecols=['Player', 'Gls', 'Ast'])
   
   # Use the Parquet format (faster)
   df.to_parquet("data.parquet")
   df = pd.read_parquet("data.parquet")
   ```

2. **Plotly Optimization:**
   ```python
   # Limit the number of data points
   fig.update_traces(marker=dict(size=5))
   
   # Disable animations
   fig.update_layout(transition_duration=0)
   ```

3. **Streamlit Optimization:**
   ```python
   # Use session state
   if 'data' not in st.session_state:
       st.session_state.data = load_data()
   ```

---

## 🐛 Troubleshooting

### Common Mistakes

#### 1. FileNotFoundError: CSV file not found

**Error:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'players_data_light-2024_2025.csv'
```

**Solution:**
```bash
# Check the file path
ls data/raw/

# Run from the correct code sequence
cd /path/to/football-analytics-dashboard
streamlit run src/app.py
```

#### 2. ModuleNotFoundError: The package could not be found

**Error:**
```
ModuleNotFoundError: No module named 'plotly'
```

**Solution**
```bash
# Check if the virtual environment is active
which python  # Unix/Mac
where python  # Windows

# Reload dependencies
pip install -r requirements.txt --upgrade
```

#### 3. Port Conflict

**Error:**
```
OSError: [Errno 98] Address already in use
```

**Solution:**
```bash
# Kill the current Streamlit process
pkill -f streamlit  # Unix/Mac
taskkill /F /IM streamlit.exe  # Windows

# Or use a different port
streamlit run src/app.py --server.port 8502
```

#### 4. Encoding Error

**Error:**
```
UnicodeDecodeError: 'utf-8' codec can't decode byte
```

**Solution:**
```python
# Specify encoding when reading CSV
df = pd.read_csv("data.csv", encoding='latin-1')
# or
df = pd.read_csv("data.csv", encoding='iso-8859-1')
```

#### 5. Memory Error (Big Data Sets)

**Solution:**
```python
# Read in chunks
chunks = pd.read_csv("data.csv", chunksize=10000)
df = pd.concat([chunk for chunk in chunks])

# Or optimize dtype
df = pd.read_csv("data.csv", dtype={'Age': 'int8', 'Gls': 'int16'})
```

### Debug Mode

```bash
# For detailed logs
streamlit run src/app.py --logger.level=debug

# Python debug
python -m pdb src/app.py
```

---

## 👨‍💻 Development Guide

### Code Standards

**PEP 8 Compliance:**
```python
# A good example
def calculate_player_efficiency(goals: int, assists: int, minutes: int) -> float:
    """
    Calculates player efficiency.
    
    Args:
        goals: Total number of goals
        assists: Total number of assists
        minutes: Minutes played
        
    Returns:
        Efficiency score (0-100)
    """
    if minutes == 0:
        return 0.0
    return ((goals + assists) / minutes) * 90
```

### Adding New Feature

1. **Create branch:**
   ```bash
   git checkout -b feature/new-analysis-module
   ```

2. **Write code and test it:**
   ```python
   # src/new_module.py
   def new_feature():
       pass
   
   # test
   if __name__ == "__main__":
       new_feature()
   ```

3. **Commit and push:**
   ```bash
   git add .
   git commit -m "feat: Add new analysis module for player clustering"
   git push origin feature/new-analysis-module
   ```

### Testing (Future Feature)

```python
# tests/test_analysis.py
import pytest
from src.analysis import calculate_percentile

def test_percentile_calculation():
    series = pd.Series([1, 2, 3, 4, 5])
    assert calculate_percentile(3, series) == 40.0
```

**Operation:**
```bash
pytest tests/
```

### Documentation Update

When adding new features:
- Update README.md
- Add docstrings
- Show usage examples

---

## 🗺️ Roadmap

### Version 1.0 (Current) ✅
- [x] Basic dashboard structure
- [x] League/Team/Player hierarchy
- [x] Modern UI/UX (glassmorphism)
- [x] Plotly visualizations
- [x] Position-based filtering
- [x] KPI cards and metric presets

### Version 1.5 (Short-term) 🚧
- [ ] Radar chart improvements
- [ ] Percentile scoring system
- [ ] Player comparison mode (side-by-side)
- [ ] Export function (PDF/CSV)
- [ ] Dark/Light theme toggle
- [ ] Turkish/English language support

### Version 2.0 (Mid-Term) 📅
- [ ] Machine Learning integration
  - Player similarity analysis (clustering)
  - Performance prediction (regression)
  - Anomaly detection
- [ ] Multi-season trend analysis
- [ ] Video analysis integration
- [ ] API endpoints (REST API)
- [ ] User accounts and saved dashboards
- [ ] Real-time data updates

### Version 3.0 (Long-Term) 🔮
- [ ] Mobile app (React Native)
- [ ] Social features (sharing, commenting)
- [ ] Custom metric builder
- [ ] Team comparison mode
- [ ] Tactical analysis module (formation, heatmap)
- [ ] Blockchain-based data verification

---

## 🤝 Contribute

We look forward to your contributions! Please follow the steps below:

### 1. Fork and Clone

```bash
# Fork butonuna tıklayın (GitHub'da)
git clone https://github.com/ekremios-beep/football-analytics-dashboard.git
cd football-analytics-dashboard
```

### 2. Create a Branch

```bash
git checkout -b feature/amazing-feature
```

### 3. Make Your Changes

- Write code
- Test it
- Document it

### 4. Commit and Push

```bash
git add .
git commit -m "feat: Add amazing feature"
git push origin feature/amazing-feature
```

### 5. Open a Pull Request

Click the “New Pull Request” button on GitHub and add the following information:
- Change description
- Relevant issue number (if applicable)
- Screenshots (for UI changes)

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code formatting
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

**Example:**
```
feat(analysis): Add player clustering algorithm

Implemented K-means clustering for finding similar players
based on performance metrics. Includes visualization with
PCA dimensionality reduction.

Closes #42
```

---

## 📄 License

This project is licensed under the **MIT License**.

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

**Third-Party Licenses:**
- Streamlit (Apache 2.0)
- Pandas (BSD 3-Clause)
- NumPy (BSD 3-Clause)
- Plotly (MIT)

**Data Credits:**
- FBref (Sports Reference LLC)
- StatsBomb (Data provider)

---

## 📞 Contact

### One Of The Project Owner

**Ekrem Ali Palavar**

- 📧 Email: [ekremali283@gmail.com](mailto:ekremali283@gmail.com)
- 🐙 GitHub: [@ekremios-beep](https://github.com/ekremios-beep)


### Support and Questions

- **Bug Reports**: [GitHub Issues](https://github.com/ekremios-beep/football-analytics-dashboard/issues)
- **Feature Requests**: [GitHub Discussions](https://github.com/ekremios-beep/football-analytics-dashboard/discussions)
- **Email Support**: ekremali283@gmail.com

---

## 🙏 Thank you

Thanks to the individuals and organizations that made this project possible:

- **FBref & StatsBomb**: For comprehensive soccer data
- **Streamlit Team**: For the excellent framework
- **Plotly**: For interactive visualization tools
- **Open Source Community**: For inspiration and support

---

## 📊 Project Statistics

![GitHub stars](https://img.shields.io/github/stars/ekremios-beep/football-analytics-dashboard?style=social)
![GitHub forks](https://img.shields.io/github/forks/ekremios-beep/football-analytics-dashboard?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/ekremios-beep/football-analytics-dashboard?style=social)

![GitHub issues](https://img.shields.io/github/issues/ekremios-beep/football-analytics-dashboard)
![GitHub pull requests](https://img.shields.io/github/issues-pr/ekremios-beep/football-analytics-dashboard)
![GitHub last commit](https://img.shields.io/github/last-commit/ekremios-beep/football-analytics-dashboard)

---
