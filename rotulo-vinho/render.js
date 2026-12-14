const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
const svg=fs.readFileSync(__dirname+'/'+(process.argv[2]||'rotulo')+'.svg','utf8');
const html=`<html><body style="margin:0">${svg}</body></html>`;
await p.setContent(html);
await p.pdf({path:__dirname+'/'+(process.argv[2]||'rotulo')+'.pdf',width:'90mm',height:'120mm',printBackground:true,pageRanges:'1'});
await p.setViewportSize({width:340,height:454});
await p.screenshot({path:__dirname+'/'+(process.argv[2]||'rotulo')+'-preview.png',clip:{x:0,y:0,width:340,height:454}});
await b.close();})();
