# AgriVision AI – Smart Farming Assistant

A beginner-friendly Flask web application prototype for farmers. It includes a mobile-friendly dashboard, rule-based crop idea form, plant-photo upload, sample market-price page, and a basic farming question form.

## Current features

- Responsive home dashboard with links to each module.
- Crop advisor using simple, transparent starter rules.
- Plant image upload (JPG, JPEG, PNG, WEBP; max 5 MB).
- Market-price display with clearly labelled demonstration values.
- Farming assistant form with a safe starter response.
- English interface with a structure that can be extended for Telugu.

## Important limitations

This is an **MVP prototype**, not a production agricultural advisory system.

- Crop suggestions are broad examples, not validated recommendations for a specific field.
- Plant photos are saved, but **AI disease detection is not implemented**.
- Market prices are **sample/demo values**, not live prices.
- Weather forecasts, irrigation sensor data, user accounts, and Telugu translations are not yet connected.
- Do not use this prototype alone to choose pesticides, fertilizers, or make financial/farming decisions. Confirm with local agricultural experts and official data sources.

## Run locally

### 1. Install Python
Install Python 3.10 or newer.

### 2. Open the project
Extract the ZIP, open the `agrivision-ai` folder in VS Code, then open its terminal.

### 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Upload to GitHub

1. Create a new empty repository on GitHub, for example `agrivision-ai`.
2. Open the project folder in VS Code terminal.
3. Run:

```bash
git init
git add .
git commit -m "Initial AgriVision AI prototype"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/agrivision-ai.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Suggested next development steps

1. Add Telugu/English language switching and accessible, large controls.
2. Connect weather forecasts from a reliable weather API.
3. Replace sample prices with verified mandi data; display source, market, date, and unit.
4. Build and validate an image-classification model using a suitable labelled plant-disease dataset; show confidence and limitations.
5. Add soil-test-based crop recommendations reviewed by agricultural experts.
6. Add authentication, database storage, privacy controls, and deployment configuration.

## Project structure

```text
agrivision-ai/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── crop_advisor.html
│   ├── disease_check.html
│   ├── market.html
│   └── chat.html
├── static/
│   ├── css/style.css
│   └── js/app.js
└── uploads/
    └── .gitkeep
```

## License

MIT License – see `LICENSE`.
