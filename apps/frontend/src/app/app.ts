import { Component, signal, inject } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { CommonModule } from '@angular/common';

export interface Pokemon {
  id: number;
  name: string;
  types: string[];
}

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, HttpClientModule, CommonModule],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  protected readonly title = signal('frontend');
  pokemon = signal<Pokemon | null>(null);
  error = signal<string | null>(null);

  private http = inject(HttpClient);

  fetchPokemon(id: string) {
    this.error.set(null);
    this.pokemon.set(null);
    if (!id) {
      this.error.set('Please provide an id');
      return;
    }
    const url = `http://localhost:8000/pokemon?id=${encodeURIComponent(id)}`;
    this.http.get<Pokemon>(url).subscribe({
      next: (res: Pokemon) => this.pokemon.set(res),
      error: () => {
        this.error.set('Error fetching pokemon');
      },
    });
  }
}
