# Angular Frontend Setup Guide

This is the Angular frontend for the AI Travel Planner application.

## Prerequisites

- Node.js (v18 or higher)
- npm (v9 or higher)

## Installation

1. Install dependencies:
```bash
cd frontend/angular-app
npm install
```

## Development

Run the development server:
```bash
npm start
```

Navigate to `http://localhost:4200/`. The application will automatically reload if you change any source files.

## Build

Build the project for production:
```bash
npm run build
```

The build artifacts will be stored in the `dist/` directory.

## Project Structure

```
src/
├── app/
│   ├── components/          # Reusable components
│   │   ├── header/         # Navigation header
│   │   ├── footer/         # Page footer
│   │   └── loading/        # Loading spinner
│   ├── pages/              # Page components
│   │   ├── home/           # Home page
│   │   └── plan-trip/      # Trip planning page
│   ├── services/           # API and business logic
│   │   └── api.service.ts  # Backend API communication
│   ├── models/             # TypeScript interfaces
│   │   └── trip.model.ts   # Trip-related models
│   ├── app.component.ts    # Root component
│   ├── app.module.ts       # App module configuration
│   └── app-routing.module.ts # Routing configuration
├── environments/           # Environment configurations
├── assets/                 # Static assets
├── styles.scss            # Global styles
└── index.html             # HTML entry point
```

## Features

- **Home Page**: Introduction to the AI Travel Planner with features and popular destinations
- **Plan Trip Page**: Interactive form to create personalized trip itineraries
- **AI Agent Collaboration**: View how multiple AI agents work together
- **Download Itinerary**: Export trip plans as markdown files
- **Responsive Design**: Mobile-friendly interface
- **Material Design**: Modern UI with Angular Material components

## Backend Integration

The frontend connects to the FastAPI backend at `http://localhost:8000`. Make sure the backend is running before using the application.

### API Endpoints Expected:

- `GET /api/health` - Health check
- `POST /api/plan-trip` - Generate trip itinerary
- `GET /api/destinations` - Get popular destinations
- `GET /api/interests` - Get available interests

## Environment Configuration

Update `src/environments/environment.ts` to change the backend API URL:

```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000'
};
```

## Technologies Used

- **Angular 17**: Frontend framework
- **Angular Material**: UI component library
- **RxJS**: Reactive programming
- **TypeScript**: Type-safe JavaScript
- **SCSS**: Styling

## Notes

⚠️ The lint errors you see are expected until you run `npm install`. They occur because the Angular dependencies haven't been installed yet.

After running `npm install`, all TypeScript errors will be resolved.
