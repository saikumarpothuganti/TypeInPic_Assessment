// Public, read-only browser checks. No uploads or authentication.
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const shots = path.join(root, '03_Screenshots');
const results = [], diagnostics = [];
const base = 'https://typeinpic.com';
async function main() {
  const browser = await chromium.launch({channel:'msedge', headless:true});
  const context = await browser.newContext({viewport:{width:1280,height:900}});
  const page = await context.newPage();
  page.on('pageerror', e => diagnostics.push({kind:'pageerror', message:e.message}));
  page.on('console', m => { if (['error','warning'].includes(m.type())) diagnostics.push({kind:'console',level:m.type(),message:m.text()}); });
  page.on('requestfailed', r => diagnostics.push({kind:'requestfailed',url:new URL(r.url()).origin+new URL(r.url()).pathname,error:r.failure()?.errorText}));
  page.on('response', r => { if(r.status()>=400) diagnostics.push({kind:'http',status:r.status(),url:new URL(r.url()).origin+new URL(r.url()).pathname}); });
  async function check(id, fn) {
    const start=Date.now();
    try { const detail=await fn(); results.push({id,status:'PASS',elapsedMs:Date.now()-start,detail}); }
    catch(e) { results.push({id,status:'FAIL',elapsedMs:Date.now()-start,detail:e.message.slice(0,500)}); }
  }
  for (const size of [{width:1280,height:900},{width:768,height:1024},{width:390,height:844}]) {
    await page.setViewportSize(size);
    await check('layout-'+size.width,async()=>{
      const response=await page.goto(base,{waitUntil:'load',timeout:45000});
      await page.getByRole('heading',{name:'Edit Text in Image. Keep the Exact Font.'}).waitFor();
      const data=await page.evaluate(()=>({clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,domContentLoadedMs:performance.getEntriesByType('navigation')[0]?.domContentLoadedEventEnd,loadMs:performance.getEntriesByType('navigation')[0]?.loadEventEnd}));
      await page.screenshot({path:path.join(shots,'pw-home-'+size.width+'.png')});
      if(data.scrollWidth>data.clientWidth) throw Error('Horizontal overflow '+JSON.stringify(data));
      return {http:response.status(),...data};
    });
  }
  await check('mobile-menu',async()=>{await page.getByRole('button',{name:'Toggle navigation menu'}).click(); await page.getByRole('link',{name:'Open Studio'}).waitFor(); await page.screenshot({path:path.join(shots,'pw-mobile-menu.png')}); return 'Open Studio visible';});
  await page.setViewportSize({width:1280,height:900});
  await check('studio-navigation',async()=>{await page.getByRole('link',{name:'Open Studio'}).click(); await page.getByRole('button',{name:'Choose File'}).waitFor(); return await page.url();});
  await check('signed-out-gate',async()=>{await page.getByText('Sign in required to upload.',{exact:false}).waitFor({state:'visible',timeout:8000}); return 'Upload gate visible';});
  await check('signin-required-fields',async()=>{await page.getByRole('button',{name:'Sign in',exact:true}).first().click(); const dialog=page.getByRole('dialog'); await dialog.getByRole('button',{name:'Sign In',exact:true}).click(); const invalid=await dialog.locator('input:invalid').count(); if(!invalid) throw Error('No invalid input'); return {invalid};});
  await check('signup-form',async()=>{await page.getByRole('button',{name:'Sign up free'}).click(); await page.getByRole('textbox',{name:'Full name'}).waitFor(); return 'Registration form visible; not submitted';});
  await check('dark-studio',async()=>{await page.getByRole('button',{name:'Close sign in dialog'}).click(); await page.getByRole('button',{name:'Switch to Dark Studio'}).click(); await page.getByRole('button',{name:'Switch to Light Studio'}).waitFor({timeout:4000}); await page.getByRole('button',{name:'Switch to Light Studio'}).click(); return 'Theme toggled and restored';});
  await check('pricing-quantity',async()=>{await page.getByRole('link',{name:'Pricing',exact:true}).click(); await page.getByRole('button',{name:'100',exact:true}).click(); await page.getByRole('button',{name:'Buy 100 generations — ₹979'}).waitFor(); return 'Quantity updated; checkout not opened';});
  for(const route of ['/blog','/guide','/compare','/privacy','/terms','/refunds']) {
    await check('route-'+route.slice(1),async()=>{const r=await page.goto(base+route,{waitUntil:'domcontentloaded',timeout:30000}); if(!r || r.status()>=400) throw Error('HTTP '+r?.status()); return {status:r.status(),title:await page.title()};});
  }
  await fs.promises.writeFile(path.join(__dirname,'browser-results.json'),JSON.stringify({date:new Date().toISOString(),results,diagnostics},null,2));
  await browser.close();
}
main().catch(e=>{console.error(e);process.exitCode=1;});
