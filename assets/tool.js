(()=>{
const el=id=>document.getElementById(id), input=el('amount'), out=el('result');
const clear=()=>{out.textContent='';input.removeAttribute('aria-invalid')};
el('money').onreset=input.oninput=clear;
el('money').onsubmit=e=>{
 e.preventDefault();clear();
 const s=input.value.trim().replace(/[۰-۹٠-٩]/g,c=>String(c.charCodeAt(0)%16)).replace(/٬/g,',');
 const n=s.replace(/,/g,'');
 if(!/^(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)$/.test(s)||n.length>18){
 input.setAttribute('aria-invalid','true');out.textContent='عدد صحیح نامنفی تا ۱۸ رقم با گروه‌بندی درست وارد کنید.';input.focus();return}
 const a=BigInt(n),r=a%10n;
 out.textContent=(a/10n).toLocaleString('fa-IR')+(r?'٫'+r.toLocaleString('fa-IR'):'')+' تومان';
};
el('unit').onchange=e=>el('next').textContent=['','واحد را از صادرکننده بپرسید.','ابتدا واحدها را یکسان کنید.','اقلام دو رسید را مقایسه کنید.'][e.target.selectedIndex];
})();
