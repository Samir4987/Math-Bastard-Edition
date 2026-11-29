const $=id=>document.getElementById(id);
let mode="convert",activeInput="value";
const DIGITS="0123456789ABCDEF",BASES=[2,5,8,10,16];
function parseValue(raw,base){
 let s=raw.trim().toUpperCase();if(!s)throw Error("Enter a number.");
 let sign=1n;if(s[0]==="-"||s[0]==="+"){if(s[0]==="-")sign=-1n;s=s.slice(1)}
 if(!s||((s.match(/\./g)||[]).length>1))throw Error("Invalid number format.");
 let [whole,frac=""]=s.split(".");if(!whole&&!frac)throw Error("Enter at least one digit.");whole=whole||"0";
 const read=part=>{let n=0n;for(const ch of part){const d=DIGITS.indexOf(ch);if(d<0||d>=base)throw Error("Digit "+ch+" is not valid in base "+base+".");n=n*BigInt(base)+BigInt(d)}return n};
 const den=BigInt(base)**BigInt(frac.length),num=(read(whole)*den+read(frac))*sign;
 return {n:num,d:den};
}
function formatValue(v,base){
 let n=v.n,d=v.d;if(d===0n)throw Error("Invalid calculation.");if(d<0n){n=-n;d=-d}const neg=n<0n;if(neg)n=-n;
 let whole=n/d,rem=n%d,out="";
 if(whole===0n)out="0";else{while(whole){out=DIGITS[Number(whole%BigInt(base))]+out;whole/=BigInt(base)}}
 if(rem){let f="";for(let i=0;i<16&&rem;i++){rem*=BigInt(base);const digit=rem/d;rem%=d;f+=DIGITS[Number(digit)]}out+="."+f.replace(/0+$/,"")}
 return (neg?"-":"")+out;
}
function add(a,b){return {n:a.n*b.d+b.n*a.d,d:a.d*b.d}}
function sub(a,b){return {n:a.n*b.d-b.n*a.d,d:a.d*b.d}}
function mul(a,b){return {n:a.n*b.n,d:a.d*b.d}}
function div(a,b){if(b.n===0n)throw Error("Division by zero is undefined.");return {n:a.n*b.d,d:a.d*b.n}}
function showSteps(lines){$("steps").replaceChildren();lines.forEach(s=>{const li=document.createElement("li");li.textContent=s;$("steps").appendChild(li)})}
function run(){
 try{
  if(mode==="convert"){
   const from=Number($("fromBase").value),to=Number($("toBase").value),v=parseValue($("value").value,from),answer=formatValue(v,to);
   $("output").textContent=answer;showSteps(["Read "+$("value").value+" using base "+from+" digits.","Represent the exact value as a fraction.","Write that value in base "+to+": "+answer+"."]);
  }else{
   const base=Number($("calcBase").value),a=parseValue($("first").value,base),b=parseValue($("second").value,base),op=$("operator").value;
   const v=op==="+"?add(a,b):op==="-"?sub(a,b):op==="*"?mul(a,b):div(a,b),answer=formatValue(v,base);
   $("output").textContent=answer;showSteps(["Read both operands in base "+base+".","Apply "+op+" using exact fractions.","Write the result in base "+base+": "+answer+"."]);
  }
 }catch(e){$("output").textContent="Cannot calculate";showSteps([e.message])}
}
function updateKeys(){
 const base=Number(mode==="convert"?$("fromBase").value:$("calcBase").value);
 document.querySelectorAll("[data-key]").forEach(b=>{const k=b.dataset.key;b.disabled=!(k==="DEL"||k==="AC"||k==="."||k==="-"||DIGITS.indexOf(k)>=0&&DIGITS.indexOf(k)<base)});
}
function setMode(next){mode=next;$("convertPanel").hidden=mode!=="convert";$("calculatePanel").hidden=mode!=="calculate";$("run").textContent=mode==="convert"?"Convert":"Calculate";document.querySelectorAll("[data-mode]").forEach(b=>b.classList.toggle("selected",b.dataset.mode===mode));activeInput=mode==="convert"?"value":"first";updateKeys()}
["value","first","second"].forEach(id=>$(id).addEventListener("focus",()=>activeInput=id));
["fromBase","calcBase"].forEach(id=>$(id).addEventListener("change",updateKeys));
document.querySelectorAll("[data-mode]").forEach(b=>b.addEventListener("click",()=>setMode(b.dataset.mode)));
document.querySelectorAll("[data-key]").forEach(b=>b.addEventListener("click",()=>{const el=$(activeInput),k=b.dataset.key;if(k==="AC")el.value="";else if(k==="DEL")el.value=el.value.slice(0,-1);else el.value+=k;el.focus()}));
$("run").addEventListener("click",run);setMode("convert");