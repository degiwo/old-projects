import { ApplicationConfig, provideBrowserGlobalErrorListeners } from '@angular/core';
<<<<<<< HEAD
import { provideHttpClient } from '@angular/common/http';
=======
>>>>>>> teambuilder-2026
import { provideRouter } from '@angular/router';

import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
<<<<<<< HEAD
  providers: [provideBrowserGlobalErrorListeners(), provideRouter(routes), provideHttpClient()],
=======
  providers: [provideBrowserGlobalErrorListeners(), provideRouter(routes)],
>>>>>>> teambuilder-2026
};
