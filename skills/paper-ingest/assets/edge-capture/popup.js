import {extractArticleDOM,collectArticleImages} from './capture_dom.js';
import {waitForDownload} from './download_capture.js';
const status=document.querySelector('#status');
const settings=await chrome.storage.local.get({selector:'',token:''});
document.querySelector('#selector').value=settings.selector;
document.querySelector('#token').value=settings.token;
document.querySelector('#settings').addEventListener('click',async()=>{
  await chrome.storage.local.set({selector:document.querySelector('#selector').value.trim(),
    token:document.querySelector('#token').value.trim()}); status.textContent='设置已保存。';
});
async function capture() {
  const [tab]=await chrome.tabs.query({active:true,currentWindow:true});
  if(!tab?.id||!/^https?:/.test(tab.url||'')) throw new Error('请在网页正文打开采集；PDF 使用浏览器保存。');
  const selector=document.querySelector('#selector').value.trim();
  const [{result}]=await chrome.scripting.executeScript({target:{tabId:tab.id},func:extractArticleDOM,args:[selector]});
  if(!result?.html) throw new Error('正文采集失败');
  status.textContent='正在采集可读取的图片…';
  const [{result:images}]=await chrome.scripting.executeScript({target:{tabId:tab.id},func:collectArticleImages,args:[selector]});
  result.assets=images.assets;
  result.warnings.push(...images.warnings);
  result.imageWarnings=images.warnings.length;
  if(new TextEncoder().encode(JSON.stringify(result)).length>64*1024*1024) throw new Error('采集文件超过 64 MiB 限制');
  return result;
}
async function save(capture) {
  const blob=new Blob([JSON.stringify(capture)],{type:'application/json'});
  const url=URL.createObjectURL(blob);
  const title=capture.title.replace(/[^\p{L}\p{N}_.-]+/gu,'_').slice(0,90)||'paper';
  const id=await chrome.downloads.download({url,filename:'paper-captures/'+title+'.capture.json',saveAs:false});
  setTimeout(()=>URL.revokeObjectURL(url),60000);
  status.textContent='文件已生成，正在等待 Edge 保存；如出现下载确认，请点击“保存”。';
  const state=await waitForDownload(chrome.downloads,id);
  return state==='complete' ? '采集文件已保存到下载目录的 paper-captures。' :
    '下载尚未完成。请在 Edge 下载菜单确认保存；完成后可在 paper-captures 中找到文件。';
}
async function send(capture) {
  const token=document.querySelector('#token').value.trim();
  if(!token) throw new Error('请先启动本机 bridge 并在设置中填写连接码。');
  const response=await fetch('http://127.0.0.1:8765/ingest',{method:'POST',
    headers:{'Content-Type':'application/json','X-Paper-Ingest-Token':token},
    body:JSON.stringify(capture),signal:AbortSignal.timeout(20000)});
  const result=await response.json();
  if(!response.ok||!result.ok) throw new Error(result.error||'本机转换失败');
  return '已转换并校验：\n'+result.markdown;
}
for(const [id,action] of [['save',save],['send',send]]) {
  document.querySelector('#'+id).addEventListener('click',async()=>{
    document.querySelectorAll('button').forEach(button=>button.disabled=true);
    status.textContent='正在采集正文…';
    try{const result=await capture();status.textContent=(await action(result))+'\n保留 '+result.assets.length+' 个图片资源；跳过 '+result.imageWarnings+' 个。';}
    catch(error){status.textContent=String(error.message||error);}
    finally{document.querySelectorAll('button').forEach(button=>button.disabled=false);}
  });
}
