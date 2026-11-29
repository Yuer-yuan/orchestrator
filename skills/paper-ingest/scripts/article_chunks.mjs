/** Bounded DOM reads: inspect once, read small chunks, assemble only complete captures. */
export async function inspectArticle(tab, {selector=''} = {}) {
  return tab.playwright.evaluate(({selector}) => {
    const root = selector ? document.querySelector(selector) : document.querySelector('article') || document.querySelector('#article') || document.querySelector('main');
    if (!root) throw new Error('No article body; use a visible article selector or save the PDF');
    const size = root.outerHTML.length;
    if (size > 2*1024*1024) throw new Error('Article exceeds 2 MiB DOM capture limit');
    if ((root.innerText || '').trim().length < 100) throw new Error('Too little article text');
    return {format:'paper-ingest-capture-v1',url:location.href,baseUrl:document.baseURI,
      title:document.title,capturedAt:new Date().toISOString(),selector,
      htmlCharacters:size,textCharacters:root.innerText.length,
      headings:[...root.querySelectorAll('h1,h2,h3')].map(n=>n.innerText)};
  }, {selector}, {timeoutMs:5000});
}

export async function readArticleChunk(tab, metadata, offset, length=65536) {
  if (!Number.isInteger(offset)||offset<0||!Number.isInteger(length)||length<1||length>65536)
    throw new Error('Use a nonnegative offset and a chunk of at most 65536 characters');
  return tab.playwright.evaluate(({selector,url,size,offset,length}) => {
    const root = selector ? document.querySelector(selector) : document.querySelector('article') || document.querySelector('#article') || document.querySelector('main');
    if (!root||location.href!==url) throw new Error('Article changed during capture; inspect again');
    const source = root.outerHTML;
    if (source.length!==size) throw new Error('Article changed during capture; inspect again');
    return {offset,html:source.slice(offset,offset+length)};
  }, {selector:metadata.selector,url:metadata.url,size:metadata.htmlCharacters,offset,length}, {timeoutMs:5000});
}

export function assembleCapture(metadata, chunks) {
  let offset=0;
  for (const chunk of chunks) {
    if (chunk.offset!==offset||typeof chunk.html!=='string') throw new Error('Missing or out-of-order article chunk');
    offset+=chunk.html.length;
  }
  if (offset!==metadata.htmlCharacters) throw new Error('Incomplete article capture');
  return {...metadata,html:chunks.map(chunk=>chunk.html).join(''),assets:[],warnings:[]};
}
