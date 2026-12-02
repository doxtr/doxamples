#!/usr/bin/env node
/**
 * Capture light and dark PNG screenshots of a busy showcase page for HTML or EPUB.
 *
 * Uses the pre-installed Puppeteer package and Chromium binary shipped with
 * doxtr/reactor (auto-discovered across arm64 and amd64).
 */

import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const puppeteer = require("/root/.nvm/versions/node/v24.22.0/lib/node_modules/@mermaid-js/mermaid-cli/node_modules/puppeteer");

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".xhtml": "application/xhtml+xml; charset=utf-8",
  ".xml": "application/xml; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".gif": "image/gif",
  ".webp": "image/webp",
  ".woff": "font/woff",
  ".woff2": "font/woff2",
  ".ttf": "font/ttf",
  ".otf": "font/otf",
};

function parseArgs(argv) {
  const opts = {};
  for (let i = 2; i < argv.length; i++) {
    const key = argv[i];
    if (!key.startsWith("--")) continue;
    const val = argv[i + 1];
    opts[key.slice(2)] = val;
    i++;
  }
  return opts;
}

function findChromium() {
  const candidates = [];
  const root = "/root/.cache/puppeteer/chrome";
  if (fs.existsSync(root)) {
    const walk = (dir) => {
      for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
        const full = path.join(dir, entry.name);
        if (entry.isDirectory()) walk(full);
        else if (entry.name === "chrome" && entry.isFile()) candidates.push(full);
      }
    };
    walk(root);
  }
  for (const sysBin of ["/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"]) {
    if (fs.existsSync(sysBin)) candidates.push(sysBin);
  }
  if (candidates.length === 0) {
    throw new Error("No Chromium binary found under /root/.cache/puppeteer/chrome or /usr/bin.");
  }
  return candidates[0];
}

function startStaticServer(rootDir) {
  const resolvedRoot = path.resolve(rootDir);
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      const reqUrl = new URL(req.url || "/", "http://127.0.0.1");
      const rel = decodeURIComponent(reqUrl.pathname).replace(/^\/+/, "");
      const filePath = path.resolve(resolvedRoot, rel || "index.html");
      if (!filePath.startsWith(resolvedRoot)) {
        res.writeHead(403);
        res.end("Forbidden");
        return;
      }
      fs.readFile(filePath, (err, data) => {
        if (err) {
          res.writeHead(404);
          res.end(`Not found: ${rel}`);
          return;
        }
        const ext = path.extname(filePath).toLowerCase();
        res.writeHead(200, { "Content-Type": MIME_TYPES[ext] || "application/octet-stream" });
        res.end(data);
      });
    });
    server.on("error", reject);
    server.listen(0, "127.0.0.1", () => {
      const addr = server.address();
      resolve({ server, baseUrl: `http://127.0.0.1:${addr.port}` });
    });
  });
}

async function waitForPageReady(page) {
  await page.evaluate(async () => {
    if (document.fonts && document.fonts.ready) {
      await document.fonts.ready;
    }
    const waitImg = (img) =>
      img.complete
        ? Promise.resolve()
        : new Promise((res) => {
            img.addEventListener("load", res, { once: true });
            img.addEventListener("error", res, { once: true });
            setTimeout(res, 2500);
          });
    await Promise.all(Array.from(document.querySelectorAll("img")).map(waitImg));
  });
  await new Promise((res) => setTimeout(res, 350));
}

async function captureMode(browser, { baseUrl, targetPage, kind, mode, outFile, viewport }) {
  const page = await browser.newPage();
  try {
    await page.setViewport(viewport);
    await page.emulateMediaFeatures([
      { name: "prefers-color-scheme", value: mode },
      { name: "prefers-reduced-motion", value: "reduce" },
    ]);
    if (kind === "html") {
      await page.evaluateOnNewDocument((scheme) => {
        try {
          window.localStorage.setItem("doxtr-color-scheme", scheme);
        } catch (_) {}
      }, mode);
    }

    const url = `${baseUrl}/${targetPage.replace(/^\/+/, "")}`;
    await page.goto(url, { waitUntil: "networkidle0", timeout: 30000 });

    if (kind === "html") {
      await page.evaluate((scheme) => {
        document.documentElement.dataset.colorScheme = scheme;
        const meta = document.getElementById("doxtr-color-scheme-meta");
        if (meta) meta.setAttribute("content", scheme);
        const toggle = document.querySelector("[data-doxtr-theme-toggle]");
        if (toggle) {
          // Force pygments + theme images if scheme didn't match stored state
          const link = document.getElementById("pygments_dark_css");
          if (link) {
            if (scheme === "dark") {
              link.media = "all";
              link.disabled = false;
            } else {
              link.media = "not all";
              link.disabled = true;
            }
          }
        }
      }, mode);
    }

    await waitForPageReady(page);
    await page.screenshot({ path: outFile, fullPage: false });
  } finally {
    await page.close();
  }
}

async function main() {
  const opts = parseArgs(process.argv);
  const kind = opts.kind;
  const input = opts.input;
  const targetPage = opts.page || (kind === "epub" ? "showcase.xhtml" : "showcase.html");
  const lightOut = opts.light;
  const darkOut = opts.dark;

  if (!kind || !input || !lightOut || !darkOut) {
    console.error("Usage: capture_screenshots.mjs --kind <html|epub> --input <dir|file.epub> [--page showcase.html] --light out-light.png --dark out-dark.png");
    process.exit(2);
  }

  let serveDir = input;
  let tmpExtract = null;
  if (kind === "epub") {
    tmpExtract = fs.mkdtempSync(path.join(os.tmpdir(), "doxamples-epub-"));
    execFileSync("python3", ["-m", "zipfile", "-e", input, tmpExtract]);
    serveDir = tmpExtract;
  }

  const viewport =
    kind === "epub"
      ? { width: 820, height: 1180, deviceScaleFactor: 2 }
      : { width: 1440, height: 1800, deviceScaleFactor: 2 };

  const executablePath = findChromium();
  const { server, baseUrl } = await startStaticServer(serveDir);
  const browser = await puppeteer.launch({
    executablePath,
    headless: true,
    args: [
      "--no-sandbox",
      "--disable-setuid-sandbox",
      "--disable-dev-shm-usage",
      "--disable-gpu",
    ],
  });

  try {
    await captureMode(browser, { baseUrl, targetPage, kind, mode: "light", outFile: lightOut, viewport });
    await captureMode(browser, { baseUrl, targetPage, kind, mode: "dark", outFile: darkOut, viewport });
    console.log(`Captured ${kind} screenshots: ${lightOut}, ${darkOut}`);
  } finally {
    await browser.close();
    server.close();
    if (tmpExtract) {
      fs.rmSync(tmpExtract, { recursive: true, force: true });
    }
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
