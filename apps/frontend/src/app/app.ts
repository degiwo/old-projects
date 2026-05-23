import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, HttpClientModule, CommonModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  pokemon = signal<any | null>(null);
  error = signal<string | null>(null);

  constructor(private http: HttpClient) { }

  fetchPokemon(id: string) {
    this.error.set(null);
    this.pokemon.set(null);
    if (!id) {
      this.error.set('Please provide an id');
      return;
    }
    const url = `http://localhost:8000/pokemon?id=${encodeURIComponent(id)}`;
    this.http.get(url).subscribe({
      next: (res) => this.pokemon.set(res as any),
      error: (err) => {
        this.error.set(err?.error?.detail || 'Error fetching pokemon');
      }
    });
  }
}
