const expressionEl=document.getElementById("expression"),answerEl=document.getElementById("answer"),stepsEl=document.getElementById("steps");
let expression="";
const PRACTICAL_EXPANSION_LIMIT=1000000n; // Expansion budget, not a numeric ceiling.
const sym=text=>({symbolic:text});
const isSym=x=>x&&typeof x==="object"&&typeof x.symbolic==="string";
const fmt=x=>isSym(x)?x.symbolic:typeof x==="bigint"?x.toString():Number.isFinite(x)?String(Number(x.toPrecision(14))):String(x);
const exact=(a,b)=>typeof a==="bigint"&&typeof b==="bigint";
function render(){expressionEl.textContent=expression||"0"}
function tokenize(input){
 const s=input.replaceAll("×","*").replaceAll("÷","/").replaceAll("−","-").replaceAll("^","**"),out=[];let i=0;
 while(i<s.length){
  if(/\s/.test(s[i])){i++;continue}
  const n=s.slice(i).match(/^(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?/i);
  if(n){const raw=n[0],integer=/^\d+$/.test(raw);out.push({type:"n",value:integer?BigInt(raw):Number(raw)});i+=raw.length;continue}
  const op=s.startsWith("**",i)?"**":s.startsWith("//",i)?"//":s[i];
  if("+-*/()%".includes(op)||op==="**"||op==="//"){out.push({type:"o",value:op});i+=op.length;continue}
  throw Error("Only numbers and arithmetic operators are supported.");
 }
 return out;
}
function calculate(input){
 const t=tokenize(input),steps=[];let p=0;
 const peek=()=>t[p]?.value,take=()=>t[p++];
 const show=(a,op,b,v)=>steps.push(fmt(a)+" "+op+" "+fmt(b)+" = "+fmt(v));
 function primary(){
  if(peek()==="+"||peek()==="-"){const op=take().value,v=primary(),r=isSym(v)?sym(op+"("+fmt(v)+")"):op==="-"?(typeof v==="bigint"?-v:-v):v;steps.push(op+fmt(v)+" = "+fmt(r));return r}
  if(peek()==="("){take();const v=addSub();if(take()?.value!==")")throw Error("Missing closing parenthesis.");return v}
  const x=take();if(!x||x.type!=="n")throw Error("Expected a number.");return x.value;
 }
 function power(){
  const a=primary();
  if(peek()==="**"){
   take();const b=unary();let v;
   if(isSym(a)||isSym(b))v=sym("("+fmt(a)+")^("+fmt(b)+")");
   else if(typeof b==="bigint"&&b<0n)v=sym("("+fmt(a)+")^("+fmt(b)+")");
   else if(typeof a==="bigint"&&typeof b==="bigint"){
    if(b>PRACTICAL_EXPANSION_LIMIT)v=sym("("+fmt(a)+")^("+fmt(b)+")");
    else v=a**b;
   }else{v=Math.pow(Number(a),Number(b));if(!Number.isFinite(v))v=sym("("+fmt(a)+")^("+fmt(b)+")")}
   show(a,"^",b,v);return v;
  }
  return a;
 }
 function unary(){return power()}
 function apply(a,op,b){
  if(isSym(a)||isSym(b))return sym("("+fmt(a)+") "+op+" ("+fmt(b)+")");
  if((op==="/"||op==="//"||op==="%")&&(b===0||b===0n))throw Error("Division by zero is undefined.");
  if(exact(a,b)){
   if(op==="+")return a+b;if(op==="-")return a-b;if(op==="*")return a*b;
   if(op==="//")return a/b;if(op==="%")return a%b;
   if(op==="/")return a%b===0n?a/b:sym("("+a.toString()+")/("+b.toString()+")");
  }
  const x=Number(a),y=Number(b);
  if(op==="+")return x+y;if(op==="-")return x-y;if(op==="*")return x*y;
  if(op==="/")return x/y;if(op==="//")return Math.floor(x/y);return x%y;
 }
 function mul(){let a=unary();while(["*","/","//","%"].includes(peek())){const op=take().value,b=unary(),v=apply(a,op,b);show(a,op,b,v);a=v}return a}
 function addSub(){let a=mul();while(peek()==="+"||peek()==="-"){const op=take().value,b=mul(),v=apply(a,op,b);show(a,op,b,v);a=v}return a}
 const result=addSub();if(p!==t.length)throw Error("Check expression syntax.");
 if(typeof result==="number"&&!Number.isFinite(result))throw Error("The numeric operation is undefined.");
 return{result,steps};
}
function solve(){
 try{
  const r=calculate(expression),a=fmt(r.result);
  answerEl.textContent="= "+a;
  stepsEl.replaceChildren();
  const note=isSym(r.result)?"Exact compact form shown. Full decimal expansion is available only when the required digits fit available memory and processing time.":typeof r.result==="bigint"?"Exact integer result (BigInt; no floating-point rounding).":"Numeric result.";
  [...(r.steps.length?r.steps:["No operations needed."]),"Final answer: "+a,note].forEach(s=>{const li=document.createElement("li");li.textContent=s;stepsEl.appendChild(li)});
 }catch(e){answerEl.textContent="Check expression";stepsEl.replaceChildren();const li=document.createElement("li");li.textContent=e.message;stepsEl.appendChild(li)}
}
document.querySelectorAll("button[data-key]").forEach(b=>b.addEventListener("click",()=>{
 const k=b.dataset.key;
 if(k==="AC"){expression="";answerEl.textContent="Answer appears here";stepsEl.innerHTML="<li>Enter an expression, then tap =.</li>"}
 else if(k==="DEL")expression=expression.slice(0,-1);
 else if(k==="±"){if(expression)expression="-("+expression+")"}
 else if(k==="="){solve();return}
 else expression+=k;
 render();
}));
render();
