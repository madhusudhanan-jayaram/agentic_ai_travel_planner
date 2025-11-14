# AI Travel Planner - Angular Frontend

Modern Angular application for AI-powered travel planning.

## 🚀 Quick Start

### Prerequisites
- Node.js (v18 or higher)
- npm (v9 or higher)
- Angular CLI (`npm install -g @angular/cli`)

### Installation

```powershell
# Install dependencies
npm install

# Start development server
npm start
# or
ng serve
```

Application will be available at: **http://localhost:4200**

### Build for Production

```powershell
npm run build
# or
ng build --configuration production
```

## 📁 Project Structure

```
src/
├── app/
│   ├── components/          # Reusable components
│   │   ├── header/
│   │   ├── footer/
│   │   └── loading/
│   ├── pages/              # Page components
│   │   ├── home/
│   │   └── plan-trip/
│   ├── services/           # API and business logic
│   │   └── api.service.ts
│   ├── models/             # TypeScript interfaces
│   │   └── trip.model.ts
│   ├── app.component.ts
│   ├── app.module.ts
│   └── app-routing.module.ts
├── assets/                 # Static files
├── environments/           # Environment configs
├── styles.scss            # Global styles
└── index.html
```

## 🔌 Backend API

Make sure the FastAPI backend is running:

```powershell
# In a separate terminal
cd ../../backend/api
python main.py
```

Backend will run at: **http://localhost:8000**

## 🎨 Features

- ✅ Modern Material Design UI
- ✅ Responsive layout
- ✅ Type-safe TypeScript
- ✅ Real-time AI agent collaboration
- ✅ Interactive trip planning
- ✅ Beautiful animations

## 🛠️ Development

```powershell
# Run dev server
ng serve

# Run tests
ng test

# Generate component
ng generate component components/my-component

# Generate service
ng generate service services/my-service
```

## 📦 Dependencies

- **@angular/core**: Angular framework
- **@angular/material**: Material Design components
- **@angular/router**: Routing
- **rxjs**: Reactive programming

## 🌐 API Endpoints

- `GET /api/health` - Health check
- `POST /api/plan-trip` - Plan a trip
- `GET /api/destinations` - Get popular destinations
- `GET /api/interests` - Get available interests
