import { defineConfig } from 'astro/config';
export default defineConfig({
  site: 'https://daikikumakura.github.io',
  build: { assets: 'assets' },
  prefetch: { prefetchAll: true, defaultStrategy: 'hover' },
});
