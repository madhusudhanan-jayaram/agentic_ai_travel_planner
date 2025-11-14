import { Injectable } from '@angular/core';
import { HttpClient, HttpErrorResponse, HttpHeaders } from '@angular/common/http';
import { Observable, throwError, timeout } from 'rxjs';
import { catchError, retry } from 'rxjs/operators';
import { environment } from '../../environments/environment';
import { TripRequest, TripResponse, Destination, HealthResponse } from '../models/trip.model';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private apiUrl = environment.apiUrl;
  private apiTimeout = environment.apiTimeout;

  private httpOptions = {
    headers: new HttpHeaders({
      'Content-Type': 'application/json'
    })
  };

  constructor(private http: HttpClient) { }

  /**
   * Health check endpoint
   */
  healthCheck(): Observable<HealthResponse> {
    return this.http.get<HealthResponse>(`${this.apiUrl}/api/health`)
      .pipe(
        retry(2),
        timeout(5000),
        catchError(this.handleError)
      );
  }

  /**
   * Plan a trip using AI agents
   */
  planTrip(tripData: TripRequest): Observable<TripResponse> {
    return this.http.post<TripResponse>(
      `${this.apiUrl}/api/plan-trip`,
      tripData,
      this.httpOptions
    ).pipe(
      timeout(this.apiTimeout),
      catchError(this.handleError)
    );
  }

  /**
   * Get list of popular destinations
   */
  getDestinations(): Observable<{ destinations: Destination[] }> {
    return this.http.get<{ destinations: Destination[] }>(`${this.apiUrl}/api/destinations`)
      .pipe(
        retry(2),
        timeout(5000),
        catchError(this.handleError)
      );
  }

  /**
   * Get available interests
   */
  getInterests(): Observable<{ interests: string[] }> {
    return this.http.get<{ interests: string[] }>(`${this.apiUrl}/api/interests`)
      .pipe(
        retry(2),
        timeout(5000),
        catchError(this.handleError)
      );
  }

  /**
   * Handle HTTP errors
   */
  private handleError(error: HttpErrorResponse) {
    let errorMessage = 'An error occurred';
    
    if (error.error instanceof ErrorEvent) {
      // Client-side error
      errorMessage = `Error: ${error.error.message}`;
    } else if (error.status === 0) {
      // Network error or CORS issue
      errorMessage = 'Cannot connect to the server. Please ensure the backend is running at ' + environment.apiUrl;
    } else {
      // Server-side error
      errorMessage = `Error Code: ${error.status}`;
      if (error.error?.detail) {
        errorMessage += `\nDetails: ${error.error.detail}`;
      } else if (error.message) {
        errorMessage += `\nMessage: ${error.message}`;
      }
    }
    
    console.error('API Error:', errorMessage, error);
    return throwError(() => new Error(errorMessage));
  }
}
