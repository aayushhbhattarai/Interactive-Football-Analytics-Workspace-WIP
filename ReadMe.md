# ⚽ Interactive Football Analytics Workspace (WIP)

An open-source Python workspace that programmatically extracts deep performance metrics for the English Premier League, flattens granular multi-indexed tables, filters statistical anomalies, and renders interactive data visualizations.

> **⚠️ PROJECT STATUS: Work in Progress (WIP)** > This project is actively being developed. Core data ingestion and filtering pipelines are complete, and basic interactive visualization structures are currently being implemented and expanded.

---

## 🚀 System Architecture & Capabilities

This project bypasses traditional, expensive commercial sports data APIs by leveraging automated open-source scraping pipelines via `soccerdata`. It processes raw data tables through structural transformations to turn complex multi-layered match matrices into flat, clean data frames.


[Main Script] ──> [SoccerData API Wrapper] ──> [FBref Cached Data Server]
      │                                                     │
      ▼                                                     ▼
[Plotly HTML Interface] <── [Pandas Clean DataFrame] <─── [HTML Parsing Engine]


---

## 🛠️ Project Roadmap & Progress Tracker

### ✅ Phase 1: Environment & Ingestion Setup (COMPLETED)

* Installed core scientific python libraries (`pandas`, `plotly`, `mplsoccer`).
* Programmatically initialized the `soccerdata.FBref` module.
* Successfully targeted specific leagues (`'ENG-Premier League'`) and competitive campaign timelines.

### ✅ Phase 2: Index Flattening & Row Filtering (COMPLETED)

* Overcame the hierarchical `MultiIndex` column header problem using custom list comprehensions to merge multi-level attributes (e.g., converting `('Playing Time', 'Min')` into `'Playing Time_Min'`).
* Isolated true first-team players by writing Boolean filter matrices to strip away substitute noise (filtering for players with `> 1000` total minutes).

### 🔄 Phase 3: Basic Interactive Visualization (IN PROGRESS / CURRENT STEP)

* Connected the cleaned, filtered `pandas` data frame directly into the `plotly.express` engine.
* Flattened the DataFrame's structural margin layout using `.reset_index()` to expose data attributes directly to the plotting framework.
* Currently generating hover-responsive scatter charts tracking baseline metrics like **Goals vs. Assists** (`Performance_Gls` vs `Performance_Ast`).

### 📋 Phase 4: Future Implementations (UPCOMING)

* **Dynamic CLI Selection Prompts:** Introduce user execution gates using Python `input()` menus to allow analysts to choose custom X and Y comparison variables dynamically in the terminal.
* **Granular Attribute Expansion:** Shift from `stat_type='standard'` profiles to deep tactical categories like passing accuracy patterns, defensive actions (`stat_type='misc'`), and shooting maps.
* **Pitch Canvas Topography:** Integrate the `mplsoccer` plotting grid to build positional event distribution charts and visual coordinate tracking.

---

## 📁 Repository Structure

```text
football-analytics-workspace/
│
├── main.py              # Core script executing ingestion, cleaning, and charting
├── requirements.txt     # Environment dependency manifest
└── README.md            # System overview, progress logs, and blueprints


---

## 💻 Installation & Execution Blueprint

### 1. Environment Deployment

Ensure your system is operating with Python 3.11+. Clone this repository to your workspace, open your terminal inside the project directory, and download the active toolkit matrix:

```bash
python -m pip install --upgrade pip
python -m pip install soccerdata pandas plotly express mplsoccer scipy seaborn

```

### 2. Launching the Workspace

Execute the main application pipeline directly from your workspace CLI:

python main.py


---

*Disclaimer: This repository is built strictly for pedagogical research, open-source portfolio demonstration, and personal sports analytics profiling.*

