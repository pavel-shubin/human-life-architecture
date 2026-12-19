const IGNORED_TAGS = new Set(['SCRIPT', 'STYLE', 'NOSCRIPT', 'IFRAME', 'INPUT', 'TEXTAREA', 'SELECT']);
function safeFilename(value) {
  const map = {а:'a',б:'b',в:'v',г:'g',д:'d',е:'e',ё:'yo',ж:'zh',з:'z',и:'i',й:'y',к:'k',л:'l',м:'m',н:'n',о:'o',п:'p',р:'r',с:'s',т:'t',у:'u',ф:'f',х:'h',ц:'ts',ч:'ch',ш:'sh',щ:'shch',ъ:'',ы:'y',ь:'',э:'e',ю:'yu',я:'ya'};
  const slug=value.toLocaleLowerCase('ru').split('').map(c=>map[c]??c).join('').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
  return (slug||'hla-article').slice(0,90)+'.pdf';
}
function imageDataUrl(image) {
  if(image.src?.startsWith('data:')) return image.src;
  if(!image.complete||!image.naturalWidth) return null;
  try { const canvas=document.createElement('canvas'); canvas.width=image.naturalWidth; canvas.height=image.naturalHeight; canvas.getContext('2d').drawImage(image,0,0); return canvas.toDataURL('image/png'); } catch { return null; }
}
function inlineRuns(node) {
  if(node.nodeType===Node.TEXT_NODE){const value=node.nodeValue.replace(/\s+/g,' ');return value?[{text:value}]:[];}
  if(node.nodeType!==Node.ELEMENT_NODE||IGNORED_TAGS.has(node.tagName)||node.hidden)return [];
  if(node.tagName==='BR')return [{text:'\n'}];
  if(node.tagName==='IMG')return [{text:node.alt?'['+node.alt+']':'[Изображение]'}];
  const runs=[]; for(const child of node.childNodes)runs.push(...inlineRuns(child)); if(!runs.length)return runs;
  const style={}; if(['STRONG','B'].includes(node.tagName))style.bold=true; if(['EM','I'].includes(node.tagName))style.italics=true;
  if(node.tagName==='U')style.decoration='underline';
  if(node.tagName==='A'){const href=node.getAttribute('href');if(/^(https?:|mailto:)/i.test(href||''))style.link=href;}
  if(node.tagName==='BUTTON')style.color='#52695b';
  return Object.keys(style).length?runs.map(run=>({...run,...style})):runs;
}
function renderList(list,ordered){const items=[...list.children].filter(child=>child.tagName==='LI').map(item=>({text:inlineRuns(item),margin:[0,2,0,2]}));return items.length?(ordered?{ol:items,margin:[0,4,0,10]}:{ul:items,margin:[0,4,0,10]}):null;}
function renderTable(table){
 const body=[...table.rows].map(row=>[...row.cells].map(cell=>({text:inlineRuns(cell),bold:cell.tagName==='TH',fillColor:cell.tagName==='TH'?'#f0eee7':undefined,margin:[6,5,6,5]})));
 if(!body.length)return null;const count=Math.max(...body.map(row=>row.length));body.forEach(row=>{while(row.length<count)row.push({text:''});});
 return {table:{headerRows:table.querySelector('thead')||[...table.rows[0]?.cells||[]].some(cell=>cell.tagName==='TH')?1:0,widths:Array(count).fill('*'),body},layout:{hLineColor:()=> '#d9d7cf',vLineColor:()=> '#e5e2da',paddingLeft:()=>4,paddingRight:()=>4,paddingTop:()=>3,paddingBottom:()=>3},fontSize:9,margin:[0,5,0,12]};
}
function renderBlock(node){
 if(node.nodeType!==Node.ELEMENT_NODE||IGNORED_TAGS.has(node.tagName)||node.hidden)return [];
 const tag=node.tagName;
 if(tag==='UL'||tag==='OL'){const list=renderList(node,tag==='OL');return list?[list]:[];}
 if(tag==='TABLE'){const table=renderTable(node);return table?[table]:[];}
 if(tag==='IMG'){const data=imageDataUrl(node);return data?[{image:data,fit:[460,300],alignment:'center',margin:[0,8,0,12]}]:[{text:node.alt?'['+node.alt+']':'[Изображение недоступно для встраивания]',italics:true,color:'#777777',margin:[0,4,0,8]}];}
 if(tag==='FIGCAPTION')return [{text:inlineRuns(node),fontSize:8.5,italics:true,color:'#777777',alignment:'center',margin:[0,0,0,12]}];
 if(['H1','H2','H3','H4'].includes(tag)){const style=tag==='H1'?'title':tag==='H2'?'sectionHeading':tag==='H3'?'subHeading':'minorHeading';return [{text:inlineRuns(node),style,margin:[0,tag==='H2'?18:12,0,7],keepWithNext:true}];}
 if(tag==='BLOCKQUOTE')return [{text:inlineRuns(node),style:'quote',margin:[14,8,8,12]}];
 if(tag==='HR')return [{canvas:[{type:'line',x1:0,y1:0,x2:480,y2:0,lineWidth:0.6,lineColor:'#d8d5cc'}],margin:[0,8,0,12]}];
 if(tag==='P'){const text=inlineRuns(node);return text.length?[{text,style:node.classList.contains('article-lead-paragraph')?'lead':'paragraph',margin:[0,0,0,9],widows:2,orphans:2}]:[];}
 if(['DIV','SECTION','FIGURE','ARTICLE'].includes(tag)){const result=[];for(const child of node.childNodes)result.push(...renderBlock(child));return result;}
 const inline=inlineRuns(node);return inline.length?[{text:inline,style:'paragraph',margin:[0,0,0,7]}]:[];
}
function articleContent(element){const content=[];for(const child of element.childNodes)content.push(...renderBlock(child));return content;}
export function downloadArticlePdf({title,lead='',meta='',articleElement}){
 if(!window.pdfMake?.createPdf)throw new Error('PDFMake is not available');if(!articleElement)throw new Error('Article content is missing');
 const blocks=articleContent(articleElement);if(!blocks.length)throw new Error('Article is empty');
 const definition={
  pageSize:'A4',pageMargins:[58,64,58,58],info:{title,subject:'Статья из открытой библиотеки HLA',author:'Архитектура человеческой жизни',creator:'HLA'},
  defaultStyle:{font:'Roboto',fontSize:11,color:'#292b25',lineHeight:1.42},
  styles:{brand:{fontSize:9,bold:true,color:'#6c8173',characterSpacing:1.1},kicker:{fontSize:8,color:'#777a70',characterSpacing:0.7},title:{fontSize:25,bold:true,color:'#292b25',lineHeight:1.16},lead:{fontSize:12,color:'#50534a',lineHeight:1.42},sectionHeading:{fontSize:17,bold:true,color:'#292b25',lineHeight:1.2},subHeading:{fontSize:13,bold:true,color:'#52695b'},minorHeading:{fontSize:11,bold:true},paragraph:{fontSize:11,lineHeight:1.42},quote:{fontSize:10.5,italics:true,color:'#50534a',background:'#f4f2ec',margin:[12,7,8,9]}},
  header:page=>page===1?null:({text:'АРХИТЕКТУРА ЧЕЛОВЕЧЕСКОЙ ЖИЗНИ  ·  '+title,margin:[58,25,58,0],fontSize:7,color:'#96988e'}),
  footer:(page,pages)=>({columns:[{text:'HLA · ОТКРЫТАЯ БИБЛИОТЕКА',alignment:'left',fontSize:7,color:'#96988e'},{text:page+' / '+pages,alignment:'right',fontSize:8,color:'#777a70'}],margin:[58,0,58,22]}),
  content:[{text:'АРХИТЕКТУРА ЧЕЛОВЕЧЕСКОЙ ЖИЗНИ',style:'brand',margin:[0,0,0,20]},{text:meta||'ОТКРЫТАЯ БИБЛИОТЕКА · СТАТЬЯ',style:'kicker',margin:[0,0,0,10]},{text:title,style:'title',margin:[0,0,0,12]},...(lead?[{text:lead,style:'lead',margin:[0,0,0,12]}]:[]),{canvas:[{type:'line',x1:0,y1:0,x2:479,y2:0,lineWidth:0.7,lineColor:'#d8d5cc'}],margin:[0,0,0,18]},...blocks]
 };
 // Start the download synchronously within the click activation window.
 window.pdfMake.createPdf(definition).download(safeFilename(title));
}