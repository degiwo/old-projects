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
  first_split: string | null;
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

  // Duplicate search state (independent second search)
  pokemon2 = signal<Pokemon | null>(null);
  error2 = signal<string | null>(null);

  // New signals for criteria search
  pokemons = signal<Pokemon[]>([]);
  searchError = signal<string | null>(null);
  searching = signal(false);

  // Sorting & pagination state
  sortColumn = signal<'name' | 'id' | 'total'>('name');
  sortDirection = signal<'asc' | 'desc'>('asc');
  pageSize = signal<number>(25);
  pageIndex = signal<number>(0); // zero-based

  private http = inject(HttpClient);

  fetchPokemon(id: string) {
    this.error.set(null);
    this.pokemon.set(null);
    const raw = (id ?? '').trim();
    if (!raw) {
      this.error.set('Please provide an id or name');
      return;
    }
    // Decide whether to send id or name: numeric-only => id, otherwise name
    let url: string;
    if (/^\d+$/.test(raw)) {
      // treat as id
      url = `http://localhost:8000/pokemon?id=${encodeURIComponent(parseInt(raw, 10))}`;
    } else {
      const name = raw.toLowerCase();
      url = `http://localhost:8000/pokemon?name=${encodeURIComponent(name)}`;
    }
    this.http.get<Pokemon>(url).subscribe({
      next: (res: Pokemon) => this.pokemon.set(res),
      error: () => {
        this.error.set('Error fetching pokemon');
      },
    });
  }

  // Handler for the duplicated independent search box
  fetchPokemon2(id: string) {
    this.error2.set(null);
    this.pokemon2.set(null);
    const raw = (id ?? '').trim();
    if (!raw) {
      this.error2.set('Please provide an id or name');
      return;
    }
    // Decide whether to send id or name: numeric-only => id, otherwise name
    let url: string;
    if (/^\d+$/.test(raw)) {
      // treat as id
      url = `http://localhost:8000/pokemon?id=${encodeURIComponent(parseInt(raw, 10))}`;
    } else {
      const name = raw.toLowerCase();
      url = `http://localhost:8000/pokemon?name=${encodeURIComponent(name)}`;
    }
    this.http.get<Pokemon>(url).subscribe({
      next: (res: Pokemon) => this.pokemon2.set(res),
      error: () => {
        this.error2.set('Error fetching pokemon');
      },
    });
  }

  // Search by criteria: types (comma-separated), min_total_stat, has_move, split
  searchByCriteria(typesCsv: string, minTotal: string, hasMove: string, split: string) {
    this.searchError.set(null);
    this.pokemons.set([]);
    this.searching.set(true);
    this.pageIndex.set(0); // reset to first page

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
    if (split && split.trim() !== '') {
      params.push(`split=${encodeURIComponent(split)}`);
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

  // Helpers for sorting/pagination
  private totalStats(p: Pokemon): number {
    const s = p.stats;
    return s.hp + s.attack + s.defense + s.special_attack + s.special_defense + s.speed;
  }

  changeSort(column: 'name' | 'id' | 'total') {
    if (this.sortColumn() === column) {
      // toggle
      this.sortDirection.set(this.sortDirection() === 'asc' ? 'desc' : 'asc');
    } else {
      this.sortColumn.set(column);
      this.sortDirection.set('asc');
    }
  }

  displayedPokemons(): Pokemon[] {
    const arr = [...this.pokemons()];
    const col = this.sortColumn();
    const dir = this.sortDirection();
    arr.sort((a, b) => {
      let cmp = 0;
      if (col === 'name') {
        cmp = a.name.localeCompare(b.name);
      } else if (col === 'id') {
        cmp = a.id - b.id;
      } else if (col === 'total') {
        cmp = this.totalStats(a) - this.totalStats(b);
      }
      return dir === 'asc' ? cmp : -cmp;
    });
    const start = this.pageIndex() * this.pageSize();
    return arr.slice(start, start + this.pageSize());
  }

  totalPages(): number {
    return Math.max(1, Math.ceil(this.pokemons().length / this.pageSize()));
  }

  nextPage() {
    if (this.pageIndex() < this.totalPages() - 1) this.pageIndex.set(this.pageIndex() + 1);
  }

  prevPage() {
    if (this.pageIndex() > 0) this.pageIndex.set(this.pageIndex() - 1);
  }

  setPageSize(size: number) {
    this.pageSize.set(size);
    this.pageIndex.set(0);
  }
}
