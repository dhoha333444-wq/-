from pathlib import Path
import re

ROOT = Path('/home/ubuntu/unit3-lesson1-instructional-design')
sample = (ROOT / 'sample/scene01.html').read_text(encoding='utf-8')

# Preserve the approved stage and character designs. Replace only the scene-specific script/content.
sample = sample.replace('<title>عينة متحركة — التصميم التعليمي</title>', '<title>محرك مشاهد — التصميم التعليمي</title>')
sample = sample.replace('عينة رسوم متحركة تعليمية عن التصميم التعليمي', 'مشاهد رسوم متحركة تعليمية عن التصميم التعليمي')
sample = sample.replace('<text id="boardTitle" x="640" y="210" text-anchor="middle" font-size="32" font-weight="700">درس بلا مسار واضح</text>', '<text id="boardTitle" x="640" y="210" text-anchor="middle" font-size="32" font-weight="700">التصميم التعليمي</text>')
sample = sample.replace('<text id="boardSub" x="640" y="250" text-anchor="middle" font-size="19" fill="#527b75">تتبع العناصر المتناثرة</text>', '<text id="boardSub" x="640" y="250" text-anchor="middle" font-size="19" fill="#527b75">مشاهد الدرس</text>')
sample = sample.replace('عينة متحركة — مدخل إلى التصميم التعليمي', 'الدرس الأول من الوحدة الثالثة — التصميم التعليمي')
needle = '<text id="boardSub" x="640" y="250" text-anchor="middle" font-size="19" fill="#527b75">مشاهد الدرس</text>'
sample = sample.replace(needle, needle + '\n<g id="sceneContent"></g>')

script = r'''<script>
const NS='http://www.w3.org/2000/svg';
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>{x=clamp(x);return x*x*(3-2*x)};
const palette={teal:'#64a99b',gold:'#e2bd68',coral:'#d7896f',violet:'#9a83bf',blue:'#5b9ea6',green:'#7ca96c'};
function svgEl(tag,attrs={}){const e=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);return e;}
function addText(parent,x,y,lines,size=19,weight=700,color='#173b40',anchor='middle'){
  const t=svgEl('text',{x,y,'text-anchor':anchor,'font-size':size,'font-weight':weight,fill:color,direction:'rtl','unicode-bidi':'plaintext'});
  const arr=Array.isArray(lines)?lines:[lines];
  const top=y-(arr.length-1)*size*.58;
  arr.forEach((line,i)=>{const sp=svgEl('tspan',{x, y:top+i*size*1.25});sp.textContent=line;t.appendChild(sp);});
  parent.appendChild(t);return t;
}
function addNode(parent,n,i){
  const g=svgEl('g',{class:'sceneNode','data-i':i,opacity:0});
  const r=svgEl('rect',{x:0,y:0,width:n.w,height:n.h,rx:n.r||18,fill:'#fff',stroke:n.color||palette.teal,'stroke-width':3,class:'nodeRect'});g.appendChild(r);
  if(n.number){const c=svgEl('circle',{cx:n.w-31,cy:25,r:18,fill:n.color||palette.teal});g.appendChild(c);addText(g,n.w-31,31,String(n.number),16,700,'#fff');}
  if(n.dot){g.appendChild(svgEl('circle',{cx:n.w-28,cy:n.h/2,r:9,fill:n.color||palette.teal}));}
  if(n.lines){addText(g,n.w/2,n.h/2+6,n.lines,n.size||20,700,n.textColor||'#173b40');}
  if(n.sub){addText(g,n.w/2,n.h-13,n.sub,n.subSize||14,400,'#527b75');}
  if(n.icon){addText(g,n.w/2,35,n.icon,24,700,n.color||palette.teal);}
  g.dataset.x=n.x;g.dataset.y=n.y;g.dataset.w=n.w;g.dataset.h=n.h;
  parent.appendChild(g);return g;
}
function addLine(parent,x1,y1,x2,y2,color='#77b6aa',width=5){parent.appendChild(svgEl('path',{d:`M${x1} ${y1} L${x2} ${y2}`,fill:'none',stroke:color,'stroke-width':width,'stroke-linecap':'round','marker-end':'url(#arrow)',opacity:.65}));}
function addPath(parent,d,color='#77b6aa',width=5){parent.appendChild(svgEl('path',{d,fill:'none',stroke:color,'stroke-width':width,'stroke-linecap':'round','stroke-linejoin':'round','marker-end':'url(#arrow)',opacity:.6}));}
function node(x,y,w,h,lines,color,more={}){return {x,y,w,h,lines:Array.isArray(lines)?lines:[lines],color,...more};}
const scenes={
  2:{title:'مفهوم التصميم التعليمي',sub:'عملية منهجية تربط النظرية بالتطبيق',nodes:[
    node(790,286,210,92,['مبادئ التعلم','والتعليم'],palette.violet,{sub:'جانب نظري',subSize:15}),
    node(535,286,210,92,['أنشطة ومواد','تعليمية'],palette.teal,{sub:'محددات للتطبيق',subSize:15}),
    node(280,286,210,92,['منظومة تعليمية','بكفاءة وفاعلية'],palette.gold,{sub:'تخطيط منهجي',subSize:15})
  ],lines:[[790,332,745,332],[535,332,490,332]]},
  3:{title:'أهمية التصميم التعليمي',sub:'فوائد التخطيط المنهجي في العملية التعليمية',nodes:[
    node(790,275,210,88,['توجيه الانتباه','نحو الأهداف'],palette.gold,{number:'١'}),
    node(535,275,210,88,['زيادة فرص','نجاح التعليم'],palette.teal,{number:'٢'}),
    node(280,275,210,88,['توفير الوقت','والجهد'],palette.coral,{number:'٣'}),
    node(790,380,210,88,['تواصل وتفاعل','وتنسيق'],palette.violet,{number:'٤'}),
    node(535,380,210,88,['تقليل التوتر','والعشوائية'],palette.blue,{number:'٥'}),
    node(280,380,210,88,['تنسيق التصميم','والتطبيق'],palette.green,{number:'٦'})
  ]},
  4:{title:'الخطوات التسع للتصميم التعليمي',sub:'مسار مترابط — الخطوات متداخلة ومتفاعلة',nodes:[
    node(790,275,210,72,['تحديد الهدف','التعليمي'],palette.gold,{number:'١',size:18}),
    node(535,275,210,72,['تحليل المحتوى','التعليمي'],palette.teal,{number:'٢',size:18}),
    node(280,275,210,72,['تحديد السلوك','المدخلي'],palette.coral,{number:'٣',size:18}),
    node(790,350,210,72,['كتابة الأهداف','الأدائية'],palette.violet,{number:'٤',size:18}),
    node(535,350,210,72,['اختبارات محكية','المرجع'],palette.blue,{number:'٥',size:18}),
    node(280,350,210,72,['تطوير استراتيجيات','التعليم'],palette.green,{number:'٦',size:18}),
    node(790,425,210,72,['تنظيم المحتوى','التعليمي'],palette.teal,{number:'٧',size:18}),
    node(535,425,210,72,['تطوير المواد','واختبارها'],palette.coral,{number:'٨',size:18}),
    node(280,425,210,72,['تصميم التقويم','التكويني وتنفيذه'],palette.gold,{number:'٩',size:17})
  ]},
  5:{title:'نماذج التصميم التعليمي',sub:'تختلف النماذج في البساطة والتعقيد وترتيب المراحل',nodes:[
    node(790,280,210,84,['تصور منظم','لخطوات التصميم'],palette.violet,{sub:'مراحل وعلاقات',subSize:14}),
    node(535,280,210,84,['نماذج متعددة','ومسارات مختلفة'],palette.teal,{sub:'ترتيب ومكونات',subSize:14}),
    node(280,280,210,84,['تحسين التعليم','والتعلم'],palette.gold,{sub:'هدف للنماذج',subSize:14}),
    node(660,385,210,84,['تحسين الإدارة','والتنظيم'],palette.coral,{sub:'هدف للنماذج',subSize:14}),
    node(405,385,210,84,['تقويم وتغذية','راجعة وتنقيح'],palette.blue,{sub:'وتختبر نظريات التعلم',subSize:14})
  ]},
  6:{title:'نموذج ADDIE',sub:'خمس مراحل مترابطة ومتفاعلة',nodes:[
    node(785,285,174,74,['التحليل','Analysis'],palette.coral,{size:18,subSize:13}),
    node(704,398,174,74,['التصميم','Design'],palette.gold,{size:18,subSize:13}),
    node(518,405,174,74,['التطوير','Development'],palette.green,{size:18,subSize:13}),
    node(333,335,174,74,['التنفيذ','Implementation'],palette.blue,{size:18,subSize:13}),
    node(405,272,170,74,['التقويم','Evaluation'],palette.violet,{size:18,subSize:13})
  ],center:['ADDIE','نموذج التصميم']},
  7:{title:'التحليل والتصميم',sub:'تحليل المعطيات ثم تحويلها إلى خطة للتعلم',nodes:[
    node(700,278,292,42,['تحليل الاحتياجات'],palette.coral,{size:17}),
    node(700,321,292,42,['تحليل الأهداف التعليمية'],palette.coral,{size:17}),
    node(700,364,292,42,['تحليل المحتوى التعليمي'],palette.coral,{size:17}),
    node(700,407,292,42,['خصائص المتعلمين'],palette.coral,{size:17}),
    node(700,450,292,42,['السياق والبيئة التعليمية'],palette.coral,{size:16}),
    node(285,286,292,46,['أهداف إجرائية وخاصة'],palette.teal,{size:17}),
    node(285,338,292,46,['تنظيم المحتوى'],palette.teal,{size:17}),
    node(285,390,292,46,['استراتيجيات التدريس'],palette.teal,{size:17}),
    node(285,442,292,46,['أدوات التقويم'],palette.teal,{size:17})
  ],labels:[{x:846,y:260,text:'مرحلة التحليل',color:palette.coral},{x:431,y:260,text:'مرحلة التصميم',color:palette.teal}]},
  8:{title:'التطوير والتنفيذ',sub:'من إنتاج المادة التعليمية إلى تطبيقها ومتابعتها',nodes:[
    node(705,282,280,70,['إنتاج المواد','والوسائط'],palette.violet,{size:18}),
    node(705,360,280,70,['مراجعة المحتوى','واختباره'],palette.violet,{size:18}),
    node(705,438,280,70,['التحقق من السلامة','اللغوية والتقنية'],palette.violet,{size:16}),
    node(295,282,280,70,['تطبيق المواد','في البيئة الفعلية'],palette.blue,{size:18}),
    node(295,360,280,70,['توجيه المتعلمين','وتطبيق الأنشطة'],palette.blue,{size:18}),
    node(295,438,280,70,['متابعة التقدم','وتغذية راجعة'],palette.blue,{size:18})
  ],labels:[{x:845,y:260,text:'التطوير',color:palette.violet},{x:435,y:260,text:'التنفيذ',color:palette.blue}]},
  9:{title:'التقويم في التصميم التعليمي',sub:'تقويم تكويني أثناء التصميم وتقويم ختامي بعد التطبيق',nodes:[
    node(700,265,270,104,['تقويم تكويني','يرافق مراحل التصميم'],palette.teal,{size:19,sub:'مراجعة وتحسين',subSize:15}),
    node(330,265,270,104,['تقويم ختامي','بعد التطبيق'],palette.gold,{size:19,sub:'فاعلية وجودة',subSize:15}),
    node(515,405,270,76,['قرار: اعتماد المادة','أو تعديلها'],palette.coral,{size:18})
  ],lines:[[700,316,606,316],[465,372,515,405],[650,405,820,369]]},
  10:{title:'خلاصة الدرس',sub:'التصميم التعليمي: تخطيط منهجي وتقويم يقود إلى التحسين',nodes:[
    node(785,275,185,78,['عملية','منهجية'],palette.violet,{size:19}),
    node(555,275,185,78,['خطوات','مترابطة'],palette.teal,{size:19}),
    node(340,275,185,78,['نماذج','منظمة'],palette.gold,{size:19}),
    node(470,390,185,78,['مواد','تعليمية'],palette.coral,{size:19}),
    node(715,390,185,78,['تقويم','وتحسين'],palette.blue,{size:19})
  ],center:['ADDIE','خمس مراحل مترابطة']}
};
const groups={};
for(const [id,scene] of Object.entries(scenes)){
  const g=svgEl('g',{id:`visual${id}`,display:'none'});document.getElementById('sceneContent').appendChild(g);groups[id]=g;
  if(scene.lines) scene.lines.forEach(v=>addLine(g,...v));
  if(scene.center){g.appendChild(svgEl('circle',{cx:640,cy:id==='6'?326:337,r:id==='6'?58:(id==='10'?68:94),fill:'#f5f0df',stroke:'#d9c58a','stroke-width':3}));addText(g,640,id==='6'?319:328,scene.center[0],id==='6'?31:28,700,'#173b40');addText(g,640,id==='6'?349:360,scene.center[1],id==='6'?14:13,500,'#527b75');}
  if(scene.labels) scene.labels.forEach(label=>{g.appendChild(svgEl('rect',{x:label.x-82,y:label.y-25,width:164,height:34,rx:15,fill:label.color,opacity:.16}));addText(g,label.x,label.y,label.text,17,700,label.color);});
  const arr=[];scene.nodes.forEach((n,i)=>arr.push(addNode(g,n,i)));scene._elements=arr;
}
function renderAt(t,sceneId,duration){
  const id=String(sceneId||2);const scene=scenes[id];if(!scene)return;
  duration=Math.max(1,Number(duration)||40);t=Math.max(0,Number(t)||0);const p=clamp(t/duration);
  document.getElementById('boardTitle').textContent=scene.title;
  document.getElementById('boardSub').textContent=scene.sub;
  document.getElementById('boardSub').setAttribute('opacity',(id==='7'||id==='8')?'0':'1');
  for(const [key,g] of Object.entries(groups))g.setAttribute('display',key===id?'inline':'none');
  // Hide the opening-scene card animation while keeping the approved characters and stage.
  ['cards','arrows','questionBubble','routeLabel','heroTitle'].forEach(k=>{const e=document.getElementById(k);if(e)e.setAttribute('opacity','0');});
  const nodes=scene._elements;const n=nodes.length;
  let active=Math.min(n-1,Math.floor(p*n));
  nodes.forEach((g,i)=>{
    const start=i/Math.max(1,n)*.83;
    const visible=ease((p-start)/.075);
    g.setAttribute('opacity',String(visible));
    const w=Number(g.dataset.w),h=Number(g.dataset.h),x=Number(g.dataset.x),y=Number(g.dataset.y);
    const scale=.90+.10*visible;g.setAttribute('transform',`translate(${x+w*(1-scale)/2} ${y+h*(1-scale)/2}) scale(${scale})`);
    const rect=g.querySelector('.nodeRect');
    const on=i===active&&visible>.8;
    rect.setAttribute('stroke',on?(scene.nodes[i].color||palette.teal): (scene.nodes[i].color||palette.teal));
    rect.setAttribute('stroke-width',on?'5':'3');
    rect.setAttribute('fill',on?'#f7f0dc':'#fff');
  });
  const point=ease((p-.08)/.16)*(1-ease((p-.88)/.09));
  document.getElementById('teacherArm').setAttribute('transform',`rotate(${-46*point} -43 365)`);
  const studentLift=ease((p-.72)/.14);
  document.getElementById('studentArm').setAttribute('transform',`rotate(${-70*studentLift} 38 378)`);
  const smile=ease((p-.2)/.25);
  document.getElementById('studentMouth').setAttribute('d',`M-9 320Q0 ${320+11*smile} 9 320`);
  document.getElementById('studentBrowL').setAttribute('d',`M-23 ${286+4*smile}L-10 ${289+2*smile}`);
  document.getElementById('studentBrowR').setAttribute('d',`M10 ${289+2*smile}L23 ${286+4*smile}`);
  document.getElementById('student').setAttribute('transform',`translate(132 ${Math.sin(t*1.4)*1.7})`);
  document.getElementById('teacher').setAttribute('transform',`translate(1108 ${Math.sin(t*1.7)*1.4})`);
}
window.renderAt=renderAt;window.sceneCount=Object.keys(scenes).length;
window.playScene=(sceneId,duration)=>{const started=performance.now();const step=(now)=>{const t=(now-started)/1000;renderAt(t,sceneId,duration);if(t<duration)requestAnimationFrame(step);else renderAt(duration,sceneId,duration);};requestAnimationFrame(step);};
renderAt(0,2,40);
</script>'''

start = sample.index('<script>')
end = sample.index('</script>', start) + len('</script>')
sample = sample[:start] + script + sample[end:]
(ROOT / 'src/scene_engine.html').write_text(sample, encoding='utf-8')
print('Created', ROOT / 'src/scene_engine.html')
