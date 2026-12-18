import test from 'node:test';
import assert from 'node:assert/strict';
import {estimate, explainEstimate} from './estimate.mjs';
test('image costs one',()=>assert.deepEqual(estimate({kind:'image',pages:'40',balance:'2'}),{cost:1,remaining:1,shortfall:0}));
test('PDF counts pages',()=>assert.deepEqual(estimate({kind:'pdf',pages:'4',balance:'2'}),{cost:4,remaining:0,shortfall:2}));
test('maximum PDF accepted',()=>assert.equal(estimate({kind:'pdf',pages:'40',balance:'40'}).remaining,0));
for (const pages of ['', '0','41','1.5','-1']) test('reject page count '+pages,()=>assert.throws(()=>estimate({kind:'pdf',pages,balance:'2'})));
test('reject invalid balance',()=>assert.throws(()=>estimate({kind:'image',pages:'1',balance:'-1'})));
test('reject unsupported type',()=>assert.throws(()=>estimate({kind:'other',pages:'1',balance:'2'})));
test('validation identifies the field to correct',()=>{
  assert.throws(()=>estimate({kind:'pdf',pages:'41',balance:'2'}), e=>e.field==='pages');
  assert.throws(()=>estimate({kind:'image',pages:'1',balance:''}), e=>e.field==='balance');
});
test('explanation distinguishes shortfall and local-only estimate',()=>{
  const value=estimate({kind:'pdf',pages:'4',balance:'2'});
  const text=explainEstimate('pdf',value);
  assert.match(text.summary,/Additional credits needed: 2/);
  assert.match(text.detail,/4 PDF page/);
  assert.match(text.detail,/No credits are charged/);
});
test('zero balance and exact balance remain distinct',()=>{
  assert.deepEqual(estimate({kind:'image',pages:'1',balance:'0'}),{cost:1,remaining:0,shortfall:1});
  assert.deepEqual(estimate({kind:'image',pages:'1',balance:'1'}),{cost:1,remaining:0,shortfall:0});
});
