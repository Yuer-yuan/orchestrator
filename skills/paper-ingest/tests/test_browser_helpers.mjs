import assert from 'node:assert/strict';
import test from 'node:test';
import {inspectArticle,readArticleChunk,assembleCapture} from '../scripts/article_chunks.mjs';
import {isConnectionFailure,openPaperCopy,readArticle} from '../scripts/browser_capture.mjs';

function pageFixture(source) {
  const root={outerHTML:source,innerText:'Scientific article text. '.repeat(20),
    querySelectorAll:()=>[{innerText:'Introduction'},{innerText:'Conclusions'}]};
  globalThis.document={querySelector:()=>root,baseURI:'https://example.org/paper'};
  globalThis.location={href:'https://example.org/paper'};
  return {root,tab:{playwright:{evaluate:async(callback,args)=>{
    const result=callback(args);
    // The real tool limits long strings; keep this failure in the fixture.
    if(typeof result.html==='string'&&result.html.length>200000)
      result.html=result.html.slice(0,200000)+'[Truncated]';
    return result;
  }}}};
}

test('long HTML with Unicode is captured completely in bounded reads',async()=>{
  const source='<article>'+'Long article text. '.repeat(22000)+'😀</article>';
  const {tab}=pageFixture(source);
  const capture=await readArticle(tab);
  assert.equal(capture.html,source);
  assert.equal(capture.htmlCharacters,source.length);
  assert.deepEqual(capture.headings,['Introduction','Conclusions']);
});

test('missing or truncated chunks never assemble as a complete article',async()=>{
  const {tab}=pageFixture('x'.repeat(100000));
  const metadata=await inspectArticle(tab);
  const first=await readArticleChunk(tab,metadata,0);
  assert.throws(()=>assembleCapture(metadata,[first]),/Incomplete/);
  assert.throws(()=>assembleCapture(metadata,[{offset:1,html:'x'}]),/order/);
});

test('a changed page and unbounded read request are rejected',async()=>{
  const {tab,root}=pageFixture('x'.repeat(100000));
  const metadata=await inspectArticle(tab);
  root.outerHTML+='changed';
  await assert.rejects(readArticleChunk(tab,metadata,0),/changed/);
  await assert.rejects(readArticleChunk(tab,metadata,0,200000),/65536/);
});

test('connection failures are distinct from authentication and failed copies close',async()=>{
  assert.equal(isConnectionFailure(new Error('Debugger is not attached')),true);
  assert.equal(isConnectionFailure(new Error('Sign in required')),false);
  let closed=false;
  const browser={tabs:{new:async()=>({goto:async()=>{throw new Error('navigation failed')},close:async()=>{closed=true}})}};
  await assert.rejects(openPaperCopy(browser,'https://example.org/paper'),/navigation failed/);
  assert.equal(closed,true);
});
