import { test, expect } from '@playwright/test';

test('Loads page and shows title', async ({ page }) => {
  // 1. Visit React app
  await page.goto('http://localhost:5173');

  // 2. Assert Title Header matches exact text
  const heading = await page.textContent('h1');
  expect(heading).toContain('CSV User Manager');
});