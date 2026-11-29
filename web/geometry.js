const $=id=>document.getElementById(id),PI=Math.PI;
const specs={
square_area:[["Side",null],1],square_perimeter:[["Side",null],1],
rectangle_area:[["Length","Width"],2],rectangle_perimeter:[["Length","Width"],2],
triangle_area:[["Base","Height"],2],triangle_perimeter:[["Side a","Side b","Side c"],3],heron:[["Side a","Side b","Side c"],3],
circle_area:[["Radius"],1],circle_circumference:[["Radius"],1],
cube_volume:[["Edge length"],1],cube_surface:[["Edge length"],1],
cuboid_volume:[["Length","Width","Height"],3],cuboid_surface:[["Length","Width","Height"],3],
sphere_volume:[["Radius"],1],sphere_surface:[["Radius"],1],
cylinder_volume:[["Radius","Height"],2],cylinder_surface:[["Radius","Height"],2],
cone_volume:[["Radius","Height"],2],cone_surface:[["Radius","Slant height"],2],
hypotenuse:[["Leg a","Leg b"],2],missing_leg:[["Hypotenuse","Known leg"],2],
distance:[["x₁","y₁","x₂","y₂"],4],midpoint:[["x₁","y₁","x₂","y₂"],4]};
function inputs(){const n=specs[$("operation").value][1];return Array.from({length:n},(_,i)=>{const v=Number($(String.fromCharCode(97+i)).value);if(!Number.isFinite(v))throw Error("Enter a finite number for "+specs[$("operation").value][0][i]+".");return v})}
function fmt(v,p){if(!Number.isFinite(v))return String(v);return Number(v.toFixed(p)).toString()}
function positive(values){if(values.some(v=>v<=0))throw Error("All lengths and dimensions must be greater than zero.")}
function calculate(){const op=$("operation").value,[names]=specs[op],v=inputs(),p=Number($("precision").value),n=v.map((x,i)=>names[i]+" = "+x),steps=[];let result;
const a=v[0],b=v[1],c=v[2],d=v[3];
switch(op){
case"square_area":positive(v);result=a*a;steps.push("Area of a square = side² = "+a+"².");break;
case"square_perimeter":positive(v);result=4*a;steps.push("Perimeter = 4 × side = 4 × "+a+".");break;
case"rectangle_area":positive(v);result=a*b;steps.push("Area = length × width = "+a+" × "+b+".");break;
case"rectangle_perimeter":positive(v);result=2*(a+b);steps.push("Perimeter = 2(length + width) = 2("+a+" + "+b+").");break;
case"triangle_area":positive(v);result=a*b/2;steps.push("Area = ½ × base × height = ½ × "+a+" × "+b+".");break;
case"triangle_perimeter":positive(v);if(a+b<=c||a+c<=b||b+c<=a)throw Error("These lengths do not form a valid triangle.");result=a+b+c;steps.push("Perimeter = a + b + c = "+a+" + "+b+" + "+c+".");break;
case"heron":positive(v);if(a+b<=c||a+c<=b||b+c<=a)throw Error("These lengths do not form a valid triangle.");{const s=(a+b+c)/2;result=Math.sqrt(s*(s-a)*(s-b)*(s-c));steps.push("Semi-perimeter s = (a + b + c) ÷ 2 = "+s+".","Heron's formula: Area = √[s(s−a)(s−b)(s−c)].");}break;
case"circle_area":positive(v);result=PI*a*a;steps.push("Area = πr² = π × "+a+"².");break;
case"circle_circumference":positive(v);result=2*PI*a;steps.push("Circumference = 2πr = 2 × π × "+a+".");break;
case"cube_volume":positive(v);result=a**3;steps.push("Volume = edge³ = "+a+"³.");break;
case"cube_surface":positive(v);result=6*a*a;steps.push("Surface area = 6 × edge² = 6 × "+a+"².");break;
case"cuboid_volume":positive(v);result=a*b*c;steps.push("Volume = length × width × height = "+a+" × "+b+" × "+c+".");break;
case"cuboid_surface":positive(v);result=2*(a*b+b*c+a*c);steps.push("Surface area = 2(lw + wh + lh).","Substitute: 2("+a+"×"+b+" + "+b+"×"+c+" + "+a+"×"+c+").");break;
case"sphere_volume":positive(v);result=4*PI*a**3/3;steps.push("Volume = ⁴⁄₃πr³ = 4π × "+a+"³ ÷ 3.");break;
case"sphere_surface":positive(v);result=4*PI*a*a;steps.push("Surface area = 4πr² = 4 × π × "+a+"².");break;
case"cylinder_volume":positive(v);result=PI*a*a*b;steps.push("Volume = πr²h = π × "+a+"² × "+b+".");break;
case"cylinder_surface":positive(v);result=2*PI*a*(a+b);steps.push("Total surface area = 2πr(r + h).","Substitute: 2π × "+a+" × ("+a+" + "+b+").");break;
case"cone_volume":positive(v);result=PI*a*a*b/3;steps.push("Volume = ⅓πr²h = π × "+a+"² × "+b+" ÷ 3.");break;
case"cone_surface":positive(v);result=PI*a*(a+b);steps.push("Total surface area = πr(r + l).","Substitute radius "+a+" and slant height "+b+".");break;
case"hypotenuse":positive(v);result=Math.hypot(a,b);steps.push("Pythagorean theorem: c² = a² + b².","c = √("+a+"² + "+b+"²).");break;
case"missing_leg":positive(v);if(b>=a)throw Error("The known leg must be shorter than the hypotenuse.");result=Math.sqrt(a*a-b*b);steps.push("Pythagorean theorem: missing leg² = hypotenuse² − known leg².","x = √("+a+"² − "+b+"²).");break;
case"distance":result=Math.hypot(c-a,d-b);steps.push("Distance = √[(x₂−x₁)² + (y₂−y₁)²].","Substitute: √[("+c+"−"+a+")² + ("+d+"−"+b+")²].");break;
case"midpoint":result=[(a+c)/2,(b+d)/2];steps.push("Midpoint = ((x₁+x₂)/2, (y₁+y₂)/2).","Average the x-coordinates and the y-coordinates separately.");break;
}
const output=Array.isArray(result)?"Midpoint = ("+fmt(result[0],p)+", "+fmt(result[1],p)+")":fmt(result,p);$("output").textContent=output;steps.push("Result: "+output);$("steps").replaceChildren();[...n,...steps].forEach(s=>{const li=document.createElement("li");li.textContent=s;$("steps").append(li)})}
let activeInput=null;["a","b","c","d"].forEach(id=>$(id).addEventListener("focus",()=>activeInput=$(id)));
function update(){const [names,count]=specs[$("operation").value];for(let i=0;i<4;i++){const wrap=$("wrap"+String.fromCharCode(65+i));wrap.hidden=i>=count;if(i<count){wrap.firstChild.textContent=names[i];$(String.fromCharCode(97+i)).value=({a:"5",b:"4",c:"3",d:"4"})[String.fromCharCode(97+i)]}}}
$("operation").addEventListener("change",update);$("run").addEventListener("click",()=>{try{calculate()}catch(e){$("output").textContent="Cannot calculate";$("steps").replaceChildren();const li=document.createElement("li");li.textContent=e.message;$("steps").append(li)}});
$("keypad").addEventListener("click",e=>{const button=e.target.closest("button");if(!button)return;const el=activeInput;if(!el)return;const k=button.dataset.key;if(k==="clear")el.value="";else if(k==="delete")el.value=el.value.slice(0,-1);else el.value+=k});update();