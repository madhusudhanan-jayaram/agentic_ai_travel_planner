import { Component } from '@angular/core';

@Component({
  selector: 'app-footer',
  template: `
    <footer class="footer">
      <div class="container">
        <div class="footer-content">
          <div class="footer-section">
            <h3>AI Travel Planner</h3>
            <p>Powered by intelligent agents to create your perfect journey</p>
          </div>
          <div class="footer-section">
            <h4>Features</h4>
            <ul>
              <li>AI-Powered Planning</li>
              <li>Local Recommendations</li>
              <li>Personalized Itineraries</li>
            </ul>
          </div>
          <div class="footer-section">
            <h4>About</h4>
            <ul>
              <li>Multi-Agent System</li>
              <li>OpenAI GPT-4o-mini</li>
              <li>Microsoft AutoGen</li>
            </ul>
          </div>
        </div>
        <div class="footer-bottom">
          <p>&copy; {{ currentYear }} AI Travel Planner. All rights reserved.</p>
        </div>
      </div>
    </footer>
  `,
  styles: [`
    .footer {
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
      color: white;
      padding: 40px 20px 20px;
      margin-top: 60px;
    }

    .footer-content {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 30px;
      margin-bottom: 20px;
    }

    .footer-section h3 {
      font-size: 24px;
      margin-bottom: 10px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }

    .footer-section h4 {
      font-size: 18px;
      margin-bottom: 15px;
      color: #667eea;
    }

    .footer-section p {
      color: #ccc;
      line-height: 1.6;
    }

    .footer-section ul {
      list-style: none;
      padding: 0;
    }

    .footer-section ul li {
      color: #ccc;
      margin-bottom: 8px;
      padding-left: 20px;
      position: relative;
    }

    .footer-section ul li:before {
      content: '▸';
      position: absolute;
      left: 0;
      color: #667eea;
    }

    .footer-bottom {
      text-align: center;
      padding-top: 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.1);
      color: #888;
    }

    @media (max-width: 768px) {
      .footer-content {
        grid-template-columns: 1fr;
        gap: 20px;
      }
    }
  `]
})
export class FooterComponent {
  currentYear = new Date().getFullYear();
}
