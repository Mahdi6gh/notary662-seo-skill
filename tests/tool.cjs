const assert=require('node:assert/strict'), elements={};
global.document={getElementById:id=>elements[id]??={setAttribute(){},removeAttribute(){},focus(){}}};
require('../assets/tool.js');
for(const [value,result] of [['۱۲٬۳۴۵','۱٬۲۳۴٫۵'],['١٢٠','۱۲'],['0','۰'],['1,000','۱۰۰'],['999999999999999999','۹۹٬۹۹۹٬۹۹۹٬۹۹۹٬۹۹۹٬۹۹۹٫۹'],[''],['-2'],['1.2'],['۱۲,۲'],['a'],['9'.repeat(19)]]){
 elements.amount.value=value;elements.money.onsubmit({preventDefault(){}});
 const s=elements.result.textContent;
 if(result)assert.equal(s,result+' تومان');else assert.match(s,/صحیح/);
}
elements.money.onreset();assert.equal(elements.result.textContent,'');
['صادرکننده','یکسان','اقلام'].forEach((word,i)=>{elements.unit.onchange({target:{selectedIndex:i+1}});assert(elements.next.textContent.includes(word))});
console.log('PASS');
