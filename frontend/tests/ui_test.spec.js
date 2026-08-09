import { test, expect } from '@playwright/test';
import path from 'path';

test.describe('CSV User Manager E2E Flow', () => {

  test('Complete Flow: Upload CSV -> Render Users -> Delete User', async ({ page }) => {
    // 1. Intercept network requests so the test always gets valid users instantly
    await page.route('**/upload', async route => {
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          users: [
            { id: '1', name: 'Alice', email: 'alice@test.com' },
            { id: '2', name: 'Bob', email: 'bob@test.com' }
          ]
        })
      });
    });

    await page.route('**/users/*', async route => {
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({ message: 'User deleted' })
      });
    });

    // 2. Open frontend application
    await page.goto('http://localhost:5173');
    await expect(page.locator('h1')).toHaveText('CSV User Manager');

    // 3. Attach sample CSV file
    const sampleCsvPath = path.join(__dirname, '../../sample.csv');
    await page.locator('#file-input').setInputFiles(sampleCsvPath);

    // 4. Click Upload CSV
    await page.locator('#upload-btn').click();

    // 5. Verify users render on screen
    const userItems = page.locator('#user-list li');
    await expect(userItems).toHaveCount(2, { timeout: 10000 });

    // 6. Click Delete on first item
    const deleteButtons = page.locator('.delete-btn');
    await deleteButtons.first().click();

    // 7. Assert user count decreased from 2 to 1
    await expect(userItems).toHaveCount(1);
  });

});