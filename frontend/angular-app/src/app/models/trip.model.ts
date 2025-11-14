// TypeScript interfaces for API communication

export interface TripRequest {
  destination: string;
  days: number;
  interests: string[];
  budget: string;
  travelers: number;
}

export interface AgentMessage {
  role: string;
  content: string;
  timestamp?: string;
}

export interface TripResponse {
  success: boolean;
  conversation: AgentMessage[];
  summary: string;
  metadata: {
    destination: string;
    days: number;
    travelers: number;
    budget: string;
    interests: string[];
  };
}

export interface Destination {
  name: string;
  country: string;
  emoji: string;
  description?: string;
}

export interface HealthResponse {
  status: string;
  service: string;
  version: string;
}

export interface ApiError {
  message: string;
  details?: string;
}
