import { Component, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { ApiService } from '../../services/api.service';
import { Destination } from '../../models/trip.model';

@Component({
  selector: 'app-home',
  templateUrl: './home.component.html',
  styleUrls: ['./home.component.scss']
})
export class HomeComponent implements OnInit {
  destinations: Destination[] = [];
  popularDestinations: Destination[] = [
    { name: 'Paris', country: 'France', emoji: '🇫🇷', description: 'City of Light and Romance' },
    { name: 'Tokyo', country: 'Japan', emoji: '🇯🇵', description: 'Modern Metropolis Meets Tradition' },
    { name: 'New York', country: 'USA', emoji: '🇺🇸', description: 'The City That Never Sleeps' },
    { name: 'Barcelona', country: 'Spain', emoji: '🇪🇸', description: 'Architecture and Beach Paradise' },
    { name: 'Dubai', country: 'UAE', emoji: '🇦🇪', description: 'Luxury and Innovation' },
    { name: 'London', country: 'UK', emoji: '🇬🇧', description: 'Historic and Contemporary' }
  ];

  features = [
    {
      icon: 'psychology',
      title: 'AI-Powered Planning',
      description: 'Multiple intelligent agents work together to create the perfect itinerary'
    },
    {
      icon: 'location_on',
      title: 'Local Insights',
      description: 'Get authentic recommendations from our local expert agent'
    },
    {
      icon: 'schedule',
      title: 'Optimized Schedule',
      description: 'Smart scheduling that maximizes your time and experiences'
    },
    {
      icon: 'attach_money',
      title: 'Budget-Friendly',
      description: 'Plans tailored to your budget without compromising quality'
    }
  ];

  constructor(
    private router: Router,
    private apiService: ApiService
  ) {}

  ngOnInit() {
    this.loadDestinations();
  }

  loadDestinations() {
    this.apiService.getDestinations().subscribe({
      next: (response) => {
        this.destinations = response.destinations;
      },
      error: () => {
        // Fallback to popular destinations
        this.destinations = this.popularDestinations;
      }
    });
  }

  planTrip() {
    this.router.navigate(['/plan']);
  }
}
