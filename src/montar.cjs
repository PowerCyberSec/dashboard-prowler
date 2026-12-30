// Gera o index.html único, sem dependência externa: dados, D3 e fonte embutidos.
// Uso: node src/montar.cjs
// SITE é o endereço em que a página fica publicada. Serve só para o cartão com título e imagem que aparece ao compartilhar o link.
const fs=require('fs'),esc=x=>x.replace(/<\/(script)/gi,'<\\/$1').replace(/<!--/g,'\\u003c!--');
process.chdir(require('path').join(__dirname,'..'));const SITE=(process.env.SITE_URL||'https://powercybersec.github.io/dashboard-prowler/').replace(/\/?$/,'/');
let page=fs.readFileSync('src/pagina.html','utf8');const d3=fs.readFileSync('node_modules/d3/dist/d3.min.js','utf8');
const font=fs.readFileSync('node_modules/@fontsource-variable/schibsted-grotesk/files/schibsted-grotesk-latin-wght-normal.woff2').toString('base64');
page=page.replace('<style>',()=>`<style>\n@font-face{font-family:"Schibsted Grotesk";font-weight:400 900;font-display:swap;src:url(data:font/woff2;base64,${font}) format("woff2")}`);
const data={};for(const n of['checks','frameworks','threatscore','requisitos_aws','requisitos_azure'])data[n]=JSON.parse(fs.readFileSync(`dados/${n}.json`)).rows;
const shim=`{const D=JSON.parse(document.getElementById('dados').textContent),C={},R={},O=[];let p=${fs.readFileSync('src/filtros-iniciais.json')};
const run=()=>{O.forEach(f=>f());document.querySelectorAll('[data-draw]').forEach(e=>{const f=R[e.dataset.draw];f&&f(e)})};
window.dash={data(id){if(D[id])return{status:'ok',data:D[id].slice()};const c=C[id];return c?{status:'ok',data:c.fn(...c.inputs.map(i=>dash.data(i).data))}:{status:'missing',data:[]}},calc(i,c){C[i]=c},draw(n,f){R[n]=f},params:()=>({...p}),setParams(o){p={...p,...o};run()},onData(f){O.push(f)}};
window.addEventListener('DOMContentLoaded',run);let t;window.addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(run,150)})}`;
const out='index.html',TIT='Prowler em português: guia para AWS e Azure',DESC='Guia de consulta em português: como executar o Prowler em AWS e Azure e o que significa cada uma das 897 verificações de segurança. Projeto independente.';
const og=`<meta name="description" content="${DESC}"><meta property="og:type" content="website"><meta property="og:title" content="${TIT}"><meta property="og:description" content="${DESC}">`+(SITE.length>1?`<meta property="og:url" content="${SITE}"><meta property="og:image" content="${SITE}capa.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="${SITE}">`:'');
fs.writeFileSync(out,`<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${TIT}</title>${og}<style>body{margin:0;background:#0b0711}</style></head>
<body><noscript>Este painel precisa de JavaScript ativado.</noscript>
<!-- Dados: github.com/prowler-cloud/prowler, tag 5.55.0 (Apache-2.0). D3 (ISC). Fonte Schibsted Grotesk (OFL). -->
<script type="application/json" id="dados">${JSON.stringify(data).replace(/</g,'\\u003c')}</script>
<script>${esc(d3)}</script><script>${shim}</script>
<div id="dash-root">${page}</div></body></html>`);console.log(fs.statSync(out).size)
