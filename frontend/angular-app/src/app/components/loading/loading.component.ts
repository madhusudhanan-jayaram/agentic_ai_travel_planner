import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-loading',
  template: `
    <div class="loading-container" *ngIf="isLoading">
      <div class="spinner-wrapper">
        <mat-spinner [diameter]="50"></mat-spinner>
        <p class="loading-text">{{ message }}</p>
        <p class="loading-subtext">This may take up to 2 minutes...</p>
      </div>
    </div>
  `,
  styles: [`
    .loading-container {
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 40px;
      min-height: 200px;
    }

    .spinner-wrapper {
      text-align: center;
    }

    .loading-text {
      margin-top: 20px;
      font-size: 18px;
      font-weight: 500;
      color: #667eea;
    }

    .loading-subtext {
      margin-top: 8px;
      font-size: 14px;
      color: #888;
      font-style: italic;
    }
  `]
})
export class LoadingComponent {
  @Input() isLoading = false;
  @Input() message = 'Processing your request...';
}
