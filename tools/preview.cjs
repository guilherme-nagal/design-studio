const { accessSync, constants } = require('node:fs');
const { mkdir, stat } = require('node:fs/promises');
const { delimiter, join, resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const viewports = {
  desktop: { width: 1440, height: 900 },
  mobile: { width: 390, height: 844 },
};

function findChromium() {
  const candidates = process.env.CHROMIUM_PATH
    ? [resolve(process.env.CHROMIUM_PATH)]
    : (process.env.PATH || '').split(delimiter).filter(Boolean).flatMap(
      directory => ['chromium', 'chromium-browser'].map(name => resolve(directory, name)),
    );
  for (const candidate of candidates) {
    try {
      accessSync(candidate, constants.X_OK);
      return candidate;
    } catch (error) {
      if (!['ENOENT', 'EACCES', 'ENOTDIR'].includes(error.code)) throw error;
    }
  }
  throw new Error('Chromium indisponível. Confira o PATH ou informe CHROMIUM_PATH.');
}

async function capture(browser, url, output, preset) {
  const page = await browser.newPage({
    viewport: viewports[preset],
    deviceScaleFactor: 1,
    isMobile: preset === 'mobile',
    hasTouch: preset === 'mobile',
  });
  const errors = new Set();
  page.on('pageerror', error => errors.add(error.message));
  page.on('requestfailed', request => {
    errors.add(`${request.url()} (${request.failure().errorText})`);
  });
  page.on('response', response => {
    if (response.status() >= 400) errors.add(`${response.status()} ${response.url()}`);
  });

  try {
    await page.goto(url, { waitUntil: 'load' });
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(async image => {
        image.loading = 'eager';
        if (image.currentSrc || image.src || image.srcset) await image.decode();
      }));
    });
    if (errors.size) throw new Error([...errors].join('\n'));
    const path = join(output, `${preset}.png`);
    await page.screenshot({ path, fullPage: true, animations: 'disabled' });
    console.log(`Preview ${preset} (${viewports[preset].width} px): ${path}`);
  } finally {
    await page.close();
  }
}

async function main() {
  const [source, output, preset = 'both', ...extra] = process.argv.slice(2);
  const usage = 'Uso: node tools/preview.cjs <arquivo.html> <diretório> [desktop|mobile|both]';
  if (source === '--help') {
    console.log(usage);
    return;
  }
  if (!source || !output || extra.length || !['desktop', 'mobile', 'both'].includes(preset)) {
    throw new Error(usage);
  }
  if (!(await stat(source)).isFile()) throw new Error('Informe um arquivo HTML local.');
  const executablePath = findChromium();
  await mkdir(output, { recursive: true });
  const browser = await chromium.launch({ executablePath });
  try {
    console.log(`Chromium: ${executablePath} (${browser.version()})`);
    const url = pathToFileURL(resolve(source)).href;
    const presets = preset === 'both' ? Object.keys(viewports) : [preset];
    for (const name of presets) await capture(browser, url, output, name);
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
