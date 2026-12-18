// Targeted public checks only. Never signs in, uploads, buys or submits a form.
const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const fs=require('node:fs'), path=require('node:path');
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const results=[];
 try {
  const page=await browser.newPage({viewport:{width:390,height:844}});
  async function check(name,fn) {
   try { results.push({name,status:'observed',detail:await fn()}); }
   catch(e) { results.push({name,status:'inconclusive',detail:e.message.slice(0,250)}); }
  }
  await check('mobile-studio',async()=>{
   const r=await page.goto('https://typeinpic.com/studio',{waitUntil:'domcontentloaded',timeout:30000});
   await page.getByText('Sign in required to upload.',{exact:false}).waitFor({timeout:12000});
   const widths=await page.evaluate(()=>({client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth}));
   await page.screenshot({path:path.join(__dirname,'../03_Screenshots/review-mobile-studio.png')});
   return {http:r.status(),...widths,gateVisible:true};
  });
  await check('registration-dialog',async()=>{
   await page.getByRole('button',{name:'Sign in',exact:true}).first().click();
   await page.getByRole('button',{name:'Sign up free'}).click();
   await page.getByRole('textbox',{name:'Full name'}).waitFor();
   return {visible:true,submitted:false};
  });
  await check('pricing-public-promo',async()=>{
   const r=await page.goto('https://typeinpic.com/pricing',{waitUntil:'domcontentloaded',timeout:30000});
   await page.getByRole('heading',{name:'Pay only for what you use.'}).waitFor({timeout:12000});
   const found=await page.getByText(/promo code/i).count();
   const inputs=await page.locator('input').evaluateAll(els=>els.map(e=>({type:e.type,placeholder:e.placeholder || ''})));
   return {http:r.status(),promoTextMatches:found,inputs,note:'Public page only; checkout not opened'};
  });
 } finally { await browser.close(); }
 fs.writeFileSync(path.join(__dirname,'public-review-results.json'),JSON.stringify({date:new Date().toISOString(),results},null,2));
 console.log(JSON.stringify(results,null,2));
})().catch(e=>{console.error(e);process.exitCode=1;});

