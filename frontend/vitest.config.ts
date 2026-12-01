import {defineConfig} from 'vitest/config';

export default defineConfig(({mode}) => ({
  test: {include: [mode === 'backend-observations' ? 'tests/*.integration.ts' : 'tests/**/*.test.ts']}
}));
