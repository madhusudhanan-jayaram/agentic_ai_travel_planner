# Frontend - AI Travel Planner

This directory contains the frontend applications for the AI Travel Planner.

## Available Frontends

### 🅰️ Angular (Recommended for Enterprise)
- **Location**: `angular-app/`
- **Port**: `http://localhost:4200`
- **Tech**: Angular 17+, TypeScript, SCSS

### ⚛️ React (Alternative)
- **Location**: `react-app/`
- **Port**: `http://localhost:3000`
- **Tech**: React 18+, JavaScript/TypeScript

### 🎨 Streamlit (No Node.js Required)
- **Location**: `streamlit-app/`
- **Port**: `http://localhost:8501`
- **Tech**: Python, Streamlit

### 🎛️ Gradio (No Node.js Required)
- **Location**: `gradio-app/`
- **Port**: `http://localhost:7860`
- **Tech**: Python, Gradio

## Setup Instructions

### Angular App
```powershell
cd angular-app
npm install
ng serve
```

### React App
```powershell
cd react-app
npm install
npm start
```

### Streamlit App
```powershell
cd streamlit-app
streamlit run app.py
```

### Gradio App
```powershell
cd gradio-app
python app.py
```

## Backend API
Make sure the FastAPI backend is running at `http://localhost:8000`

```powershell
cd ../backend/api
python main.py
```
