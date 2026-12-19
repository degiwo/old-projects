import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/app.config';
<<<<<<< HEAD
import { App } from './app/app.component';
=======
import { App } from './app/app';
>>>>>>> teambuilder-2026

bootstrapApplication(App, appConfig).catch((err) => console.error(err));
