const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const http=require('node:http'), fs=require('node:fs'), path=require('node:path');
const assert=require('node:assert/strict');
const types={'index.html':'text/html','styles.css':'text/css','app.mjs':'text/javascript','estimate.mjs':'text/javascript'};
const server=http.createServer((req,res)=>{
  const name=req.url==='/'?'index.html':req.url.slice(1);
  if(!types[name]){res.writeHead(404);res.end();return;}
  res.writeHead(200,{'Content-Type':types[name]});
  fs.createReadStream(path.join(__dirname,name)).pipe(res);
});
async function main(){
  await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const browser=await chromium.launch({channel:'msedge',headless:true});
  try{
    const page=await browser.newPage({viewport:{width:390,height:844}});
    await page.goto('http://127.0.0.1:'+server.address().port);
    await page.getByLabel('File type').selectOption('pdf');
    await page.getByLabel('Pages to analyze').fill('4');
    await page.getByRole('button',{name:'Calculate estimate'}).click();
    assert.match(await page.locator('#result').innerText(),/Additional credits needed: 2/);
    await page.getByRole('button',{name:'Recalculate for 2 pages'}).click();
    assert.equal(await page.locator('#pages').inputValue(),'2');
    assert.equal(await page.locator('#fit').isHidden(),true);
    await page.locator('#balance').fill('0');
    await page.locator('#balance').press('Enter');
    assert.equal(await page.locator('#fit').isHidden(),true);
    await page.locator('#balance').fill('2');
    assert.equal(await page.locator('#result').isHidden(),true);
    await page.getByLabel('Pages to analyze').fill('41');
    await page.getByRole('button',{name:'Calculate estimate'}).click();
    assert.match(await page.getByRole('alert').innerText(),/between 1 and 40/);
    assert.equal(await page.getByLabel('Pages to analyze').getAttribute('aria-invalid'),'true');
    assert.equal(await page.getByLabel('Pages to analyze').evaluate(el=>el===document.activeElement),true);
    await page.getByLabel('Pages to analyze').fill('2');
    await page.getByRole('button',{name:'Calculate estimate'}).click();
    assert.match(await page.locator('#result').innerText(),/Estimated balance afterward: 0/);
    assert.match(await page.getByRole('status').innerText(),/Estimated cost: 2/);
    const size=await page.evaluate(()=>[document.documentElement.clientWidth,document.documentElement.scrollWidth]);
    assert.equal(size[0],size[1]);
    await page.screenshot({path:path.join(__dirname,'prototype-mobile.png')});
    await page.getByRole('button',{name:'Reset inputs'}).click();
    assert.equal(await page.getByLabel('File type').inputValue(),'image');
    assert.equal(await page.locator('#pages-field').isHidden(),true);
    assert.equal(await page.locator('#result').isHidden(),true);
    assert.equal(await page.getByLabel('Available credits').inputValue(),'2');
    assert.match(await page.getByRole('status').innerText(),/Inputs reset/);
    for(const width of [320,768,1280]){
      await page.setViewportSize({width,height:800});
      await page.locator('#kind').selectOption('pdf');
      await page.locator('#pages').fill('40');
      await page.locator('#pages').press('Enter');
      assert.equal(await page.locator('#fit').isVisible(),true);
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
      await page.screenshot({path:path.join(__dirname,'../03_Screenshots/estimate-'+width+'.png'),fullPage:true});
    }
    console.log('PASS: affordable pages, zero balance, stale result, keyboard, 320/768/1280');
    console.log('PASS: PDF shortfall, field focus, live status, reset and 390px layout');
  }finally{await browser.close();server.close();}
}
main().catch(e=>{console.error(e);server.close();process.exitCode=1;});
