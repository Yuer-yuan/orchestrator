/** Observe our own download only; starting a download is not saving a file. */
export function waitForDownload(downloads, id, timeoutMs = 8000) {
  return new Promise((resolve, reject) => {
    let settled = false;
    function finish(state, error) {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      downloads.onChanged.removeListener(changed);
      if (error) reject(new Error('下载未完成：' + error));
      else resolve(state);
    }
    function changed(delta) {
      if (delta.id !== id) return;
      if (delta.state?.current === 'complete') finish('complete');
      else if (delta.state?.current === 'interrupted' || delta.error)
        finish('interrupted', delta.error?.current || 'interrupted');
    }
    const timer = setTimeout(() => finish('pending'), timeoutMs);
    downloads.onChanged.addListener(changed);
    // This also closes the race if the download completed before registration.
    downloads.search({id}).then(items => {
      const item = items[0];
      if (item?.state === 'complete') finish('complete');
      else if (item?.state === 'interrupted') finish('interrupted', item.error || 'interrupted');
    }).catch(() => finish('pending'));
  });
}
