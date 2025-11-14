import { Component } from '@angular/core';
import { Router } from '@angular/router';

@Component({
  selector: 'app-header',
  template: `
    <mat-toolbar color="primary" class="header">
      <div class="container header-content">
        <div class="logo" (click)="goHome()">
          <mat-icon>flight_takeoff</mat-icon>
          <span>AI Travel Planner</span>
        </div>
        <nav class="nav-links">
          <button mat-button routerLink="/" routerLinkActive="active" [routerLinkActiveOptions]="{exact: true}">
            <mat-icon>home</mat-icon>
            Home
          </button>
          <button mat-button routerLink="/plan" routerLinkActive="active">
            <mat-icon>explore</mat-icon>
            Plan Trip
          </button>
        </nav>
      </div>
    </mat-toolbar>
  `,
  styles: [`
    .header {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
      position: sticky;
      top: 0;
      z-index: 1000;
    }

    .header-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      width: 100%;
    }

    .logo {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 24px;
      font-weight: 700;
      cursor: pointer;
      color: white;
      transition: transform 0.3s ease;
    }

    .logo:hover {
      transform: scale(1.05);
    }

    .logo mat-icon {
      font-size: 32px;
      width: 32px;
      height: 32px;
    }

    .nav-links {
      display: flex;
      gap: 10px;
    }

    .nav-links button {
      color: white;
      display: flex;
      align-items: center;
      gap: 5px;
      font-weight: 500;
    }

    .nav-links button.active {
      background: rgba(255, 255, 255, 0.2);
      border-radius: 5px;
    }

    .nav-links button:hover {
      background: rgba(255, 255, 255, 0.15);
    }

    @media (max-width: 600px) {
      .logo span {
        font-size: 18px;
      }

      .nav-links button span {
        display: none;
      }
    }
  `]
})
export class HeaderComponent {
  constructor(private router: Router) {}

  goHome() {
    this.router.navigate(['/']);
  }
}
