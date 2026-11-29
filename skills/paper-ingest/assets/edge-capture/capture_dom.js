/** Serializable, separate page operations used by chrome.scripting. */
export function extractArticleDOM(selector = '') {
  const articles = [...document.querySelectorAll('article, #article')];
  const candidates = selector ? [...document.querySelectorAll(selector)] : articles.length ? articles : [...document.querySelectorAll('main')];
  const root = candidates.sort((a, b) => b.innerText.length - a.innerText.length)[0] || document.body;
  if (!root || root.innerText.trim().length < 100) throw new Error('没有可采集的正文；PDF 请先保存原文件。');
  let clone = root.cloneNode(true);
  const originals = [...root.querySelectorAll('img')];
  [...clone.querySelectorAll('img')].forEach((image, index) => {
    image.setAttribute('src', originals[index].currentSrc || originals[index].src || originals[index].getAttribute('data-src') || '');
    image.removeAttribute('srcset');
  });
  let title = document.title;
  const warnings = [];
  // IEEE keeps the title and abstract outside #article. Preserve both without
  // copying the surrounding navigation or separately loaded References pane.
  if (!selector && location.hostname === 'ieeexplore.ieee.org' && root.id === 'article') {
    const article = document.createElement('article');
    const heading = document.querySelector('main h1');
    if (heading?.innerText.trim()) {
      title = heading.innerText.trim();
      const h1 = document.createElement('h1'); h1.textContent = title; article.append(h1);
    }
    const abstract = document.querySelector('.abstract-desktop-div .abstract-text-content');
    if (abstract?.innerText.trim()) {
      const section = document.createElement('section');
      const h2 = document.createElement('h2'); h2.textContent = 'Abstract';
      section.append(h2, abstract.cloneNode(true)); article.append(section);
    } else {
      warnings.push({source:location.href, reason:'IEEE abstract was not available in the current page'});
    }
    article.append(clone); clone = article;
    warnings.push({source:location.href, reason:'IEEE References is a separate pane and was not captured'});
  }
  clone.querySelectorAll('script, style, nav, form, input, button, iframe, noscript, template').forEach(node => {
    // MathJax stores the already displayed equation source in these inert scripts.
    if (node.tagName.toLowerCase() === 'script' && node.type.startsWith('math/tex')) return;
    // Styles inside SVG can carry figure text and colors; the converter sanitizes them.
    if (node.tagName.toLowerCase() !== 'style' || !node.closest('svg')) node.remove();
  });
  clone.querySelectorAll('*').forEach(node => [...node.attributes].forEach(attribute => {
    if (attribute.name.startsWith('on') || ['srcdoc','formaction','ping'].includes(attribute.name)) node.removeAttribute(attribute.name);
  }));
  const html = clone.outerHTML;
  return {format:'paper-ingest-capture-v1', url:location.href, baseUrl:document.baseURI,
    title, capturedAt:new Date().toISOString(), html, htmlCharacters:html.length,
    assets:[], warnings};
}

export async function collectArticleImages(selector = '') {
  const articles = [...document.querySelectorAll('article, #article')];
  const candidates = selector ? [...document.querySelectorAll(selector)] : articles.length ? articles : [...document.querySelectorAll('main')];
  const root = candidates.sort((a, b) => b.innerText.length - a.innerText.length)[0] || document.body;
  const roots = [root];
  if (!selector && location.hostname === 'ieeexplore.ieee.org' && root.id === 'article') {
    const abstract = document.querySelector('.abstract-desktop-div .abstract-text-content');
    if (abstract) roots.push(abstract);
  }
  const elements = [...new Set(roots.flatMap(node => [...node.querySelectorAll('img, object[type^="image/"], embed[type^="image/"]')]))];
  if (elements.length > 200) throw new Error('图片过多，请指定正文选择器。');
  const assets = [], warnings = [];
  const deadline = Date.now() + 30000;
  let next = 0, totalBytes = 0;
  async function dataURL(blob) {
    if (blob.size > 16 * 1024 * 1024) throw new Error('图片过大');
    totalBytes += blob.size;
    if (totalBytes > 40 * 1024 * 1024) throw new Error('采集图片总量超过限制');
    return new Promise((resolve, reject) => {
      const reader = new FileReader(); reader.onload = () => resolve(reader.result);
      reader.onerror = () => reject(new Error('图片读取失败')); reader.readAsDataURL(blob);
    });
  }
  async function collect(element) {
    const source = element.tagName.toLowerCase() === 'object' ? element.getAttribute('data') :
      element.currentSrc || element.getAttribute('src') || element.getAttribute('data-src');
    if (!source) return;
    const url = new URL(source, document.baseURI).href;
    try {
      if (Date.now() > deadline) throw new Error('图片采集已达到时间上限');
      if (url.startsWith('data:image/')) {assets.push({url, dataUrl:url}); return;}
      if (element.tagName.toLowerCase() === 'object') {
        try {
          const svg = element.contentDocument?.documentElement;
          if (svg?.tagName.toLowerCase() === 'svg') {
            assets.push({url, dataUrl:await dataURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}))});
            return;
          }
        } catch (_) { /* Cross-origin objects remain subject to browser access rules. */ }
      }
      if (new URL(url).origin === location.origin) {
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), Math.min(8000, Math.max(1,deadline-Date.now())));
        try {
          const response = await fetch(url, {credentials:'same-origin', signal:controller.signal});
          if (!response.ok) throw new Error('HTTP ' + response.status);
          const blob = await response.blob();
          if (!blob.type.startsWith('image/')) throw new Error('资源不是图片');
          assets.push({url, dataUrl:await dataURL(blob)}); return;
        } finally {clearTimeout(timer);}
      }
      if (element.tagName.toLowerCase() === 'img' && element.naturalWidth > 0 &&
          element.naturalWidth * element.naturalHeight <= 4000000) {
        const canvas = document.createElement('canvas');
        canvas.width = element.naturalWidth; canvas.height = element.naturalHeight;
        canvas.getContext('2d').drawImage(element,0,0);
        const encoded = canvas.toDataURL('image/png');
        totalBytes += encoded.length * 0.75;
        if (totalBytes > 40 * 1024 * 1024) throw new Error('采集图片总量超过限制');
        assets.push({url, dataUrl:encoded}); return;
      }
      throw new Error('图片无法在当前页面读取');
    } catch (error) {warnings.push({source:url,reason:String(error.message || error)});}
  }
  async function worker() {
    while(next < elements.length) {const index=next++; await collect(elements[index]);}
  }
  await Promise.all(Array.from({length:Math.min(4,elements.length)},worker));
  return {assets,warnings};
}
