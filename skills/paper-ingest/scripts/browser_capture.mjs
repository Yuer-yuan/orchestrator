/** Small Browser-skill operations. Pass an already selected/documented browser.
 * Never initialize another browser, inspect profiles, or loop on a failed tab.
 */
import {mkdir, writeFile} from 'node:fs/promises';
import {dirname} from 'node:path';
import {inspectArticle,readArticleChunk,assembleCapture} from './article_chunks.mjs';

export async function findPaperTabs(browser, url) {
  return (await browser.user.openTabs()).filter(tab => tab.url === url);
}

export async function claimPaperTab(browser, observedTab) {
  if (!observedTab?.id || !observedTab.url) throw new Error('Pass a fresh observed tab object');
  return browser.user.claimTab(observedTab);
}

export function isConnectionFailure(error) {
  return /Debugger (?:is not attached|unattached)|Browser Use CDP command timed out/.test(String(error));
}

export async function openPaperCopy(browser, url) {
  if (!/^https?:\/\//.test(url)) throw new Error('Use the observed HTTP/HTTPS article URL');
  const tab = await browser.tabs.new();
  try {
    await tab.goto(url);
    return tab;
  } catch (error) {
    await tab.close().catch(() => {});
    throw error;
  }
}

export async function readArticle(tab, {selector=''} = {}) {
  const metadata=await inspectArticle(tab,{selector});
  const chunks=[];
  for(let offset=0;offset<metadata.htmlCharacters;offset+=65536)
    chunks.push(await readArticleChunk(tab,metadata,offset));
  return assembleCapture(metadata,chunks);
}

export async function saveCapture(capture, output) {
  if (capture?.format !== 'paper-ingest-capture-v1') throw new Error('Invalid capture');
  if (capture.htmlCharacters!==undefined&&capture.html.length!==capture.htmlCharacters)
    throw new Error('Incomplete article capture');
  await mkdir(dirname(output), {recursive:true});
  await writeFile(output, JSON.stringify(capture), {flag:'wx'});
  return {ok:true, capture:output, htmlCharacters:capture.html.length, assets:capture.assets.length};
}
