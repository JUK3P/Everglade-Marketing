// Renders everglade100-instagram-post.html to everglade100-instagram-post.png (1080 x 1350).
// One-time setup: npm install playwright && npx playwright install chromium
// Run: node render-instagram-post.mjs

import { fileURLToPath, pathToFileURL } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const htmlPath = path.join(here, "everglade100-instagram-post.html");
const outPath = path.join(here, "everglade100-instagram-post.png");

let chromium;
try {
    ({ chromium } = await import("playwright"));
} catch (error) {
    console.error("Playwright is not installed. Run these two commands first:");
    console.error("  npm install playwright");
    console.error("  npx playwright install chromium");
    process.exit(1);
}

const browser = await chromium.launch();

try {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
    await page.goto(pathToFileURL(htmlPath).href, { waitUntil: "networkidle" });
    await page.screenshot({ path: outPath, type: "png" });
    console.log("Saved " + outPath);
} finally {
    await browser.close();
}
