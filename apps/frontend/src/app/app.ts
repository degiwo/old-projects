import { Component, signal, inject } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { CommonModule } from '@angular/common';

export interface Move {
  name: string;
  type: string;
  category: string;
  power?: number | null;
  accuracy?: number | null;
  pp?: number | null;
}

export interface Stats {
  hp: number;
  attack: number;
  defense: number;
  special_attack: number;
  special_defense: number;
  speed: number;
}

export interface Pokemon {
  id: number;
  name: string;
  types: string[];
  stats: Stats;
  movepool: Move[];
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
