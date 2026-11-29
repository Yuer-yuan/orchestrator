import assert from 'node:assert/strict';
import test from 'node:test';
import {waitForDownload} from '../assets/edge-capture/download_capture.js';

function downloadsFixture(state = 'in_progress') {
  const listeners = new Set();
  return {listeners, search:async () => [{id:7,state}],
    onChanged:{addListener:fn=>listeners.add(fn),removeListener:fn=>listeners.delete(fn)},
    emit(delta) {for(const listener of [...listeners]) listener(delta);}};
}

test('a started download remains pending and removes its listener',async()=>{
  const downloads=downloadsFixture();
  assert.equal(await waitForDownload(downloads,7,5),'pending');
  assert.equal(downloads.listeners.size,0);
});

test('only completion of our own download is success',async()=>{
  const downloads=downloadsFixture();
  const result=waitForDownload(downloads,7,100);
  downloads.emit({id:8,state:{current:'complete'}});
  assert.equal(downloads.listeners.size,1);
  downloads.emit({id:7,state:{current:'complete'}});
  assert.equal(await result,'complete');
  assert.equal(downloads.listeners.size,0);
});

test('interrupted downloads report their error',async()=>{
  const downloads=downloadsFixture();
  const result=waitForDownload(downloads,7,100);
  downloads.emit({id:7,state:{current:'interrupted'},error:{current:'USER_CANCELED'}});
  await assert.rejects(result,/USER_CANCELED/);
  assert.equal(downloads.listeners.size,0);
});

test('a download completed before listener registration is recognized',async()=>{
  const downloads=downloadsFixture('complete');
  assert.equal(await waitForDownload(downloads,7,100),'complete');
  assert.equal(downloads.listeners.size,0);
});

test('a failed status query cannot claim the download is saved',async()=>{
  const downloads=downloadsFixture();
  downloads.search=async()=>{throw new Error('query failed');};
  assert.equal(await waitForDownload(downloads,7,100),'pending');
  assert.equal(downloads.listeners.size,0);
});
