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

  // New signals for criteria search
  pokemons = signal<Pokemon[]>([]);
  searchError = signal<string | null>(null);
  searching = signal(false);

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

  // Search by criteria: types (comma-separated), min_total_stat, has_move
  searchByCriteria(typesCsv: string, minTotal: string, hasMove: string) {
    this.searchError.set(null);
    this.pokemons.set([]);
    this.searching.set(true);

    const params: string[] = [];
    if (typesCsv) {
      typesCsv
        .split(',')
        .map((s) => s.trim())
        .filter((s) => s)
        .forEach((t) => params.push(`types=${encodeURIComponent(t)}`));
    }
    if (minTotal) {
      params.push(`min_total_stat=${encodeURIComponent(minTotal)}`);
    }
    if (hasMove) {
      params.push(`has_move=${encodeURIComponent(hasMove)}`);
    }
    const q = params.length > 0 ? `?${params.join('&')}` : '';
    const url = `http://localhost:8000/pokemon/search${q}`;

    this.http.get<Pokemon[]>(url).subscribe({
      next: (res: Pokemon[]) => {
        this.pokemons.set(res || []);
        this.searching.set(false);
      },
      error: () => {
        this.searchError.set('Error searching pokemons');
        this.searching.set(false);
      },
    });
  }
}
