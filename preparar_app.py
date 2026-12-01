# -*- coding: utf-8 -*-
"""
TRANSFORMA O ESTUDO EM APLICATIVO (PWA) — pasta app/

Instala na tela inicial, abre em tela cheia e funciona sem internet depois da
primeira visita.

Os arquivos da pasta arquivos/ (PDFs de provas, fotos) vao TODOS para a raiz
do app e o HTML e reescrito para aponta-los sem o "arquivos/" na frente: upload
de subpasta e onde mais da errado em painel de hospedagem.

    python montar.py
    python preparar_app.py
"""
import io
import os
import re
import json
import shutil

RAIZ = os.path.dirname(os.path.abspath(__file__))
ORIGEM = os.path.join(RAIZ, 'estudo.html')
IMG = os.path.join(RAIZ, 'arquivos')
SAIDA = os.path.join(RAIZ, 'app')

NOME = 'Estudos'
TITULO = 'Estudos para Concurso'
COR_FUNDO = '#3b2a16'
COR_MARCA = '#b8863b'
COR_CLARA = '#f1e4c8'


# ------------------------------------------------------------------ icone
def faz_icones():
    from PIL import Image, ImageDraw, ImageFont

    def fonte(tam):
        for c in (r'C:\Windows\Fonts\segoeuib.ttf', r'C:\Windows\Fonts\arialbd.ttf',
                  '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
                  '/System/Library/Fonts/Supplemental/Arial Bold.ttf'):
            if os.path.exists(c):
                return ImageFont.truetype(c, tam)
        return ImageFont.load_default()

    def desenha(px, margem):
        img = Image.new('RGBA', (px, px), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        m = int(px * margem)
        d.rounded_rectangle([0, 0, px - 1, px - 1], radius=int(px * 0.22),
                            fill=COR_FUNDO)
        util = px - 2 * m
        cx, cy = px / 2, m + util * 0.395
        rd = util * 0.315
        d.ellipse([cx - rd, cy - rd, cx + rd, cy + rd], fill=COR_MARCA)

        # livro aberto: duas paginas e a lombada
        larg, alt = util * 0.24, util * 0.30
        topo = cy - alt / 2
        d.rounded_rectangle([cx - larg - util * 0.01, topo, cx - util * 0.01, topo + alt],
                            radius=util * 0.02, fill='#ffffff')
        d.rounded_rectangle([cx + util * 0.01, topo, cx + larg + util * 0.01, topo + alt],
                            radius=util * 0.02, fill=COR_CLARA)
        for i in range(3):
            y = topo + alt * (0.28 + i * 0.2)
            d.line([cx - larg + util * 0.03, y, cx - util * 0.04, y], fill=COR_MARCA,
                   width=max(1, int(util * 0.012)))
        # nome
        f = fonte(max(7, int(util * 0.150)))
        bb = d.textbbox((0, 0), NOME, font=f)
        d.text(((px - (bb[2] - bb[0])) / 2 - bb[0], m + util * 0.79 - bb[1]),
               NOME, font=f, fill='#e8f3ee')
        return img

    os.makedirs(SAIDA, exist_ok=True)
    saidas = []
    for px in (192, 512):
        p = os.path.join(SAIDA, f'icone-{px}.png')
        desenha(px, 0.10).save(p)
        saidas.append(p)
    p = os.path.join(SAIDA, 'icone-maskable-512.png')
    desenha(512, 0.20).save(p)
    saidas.append(p)
    desenha(64, 0.10).save(os.path.join(SAIDA, 'favicon.png'))
    return saidas


MANIFEST = {
    'name': TITULO,
    'short_name': NOME,
    'description': 'Questoes, resumos, aulas, simulado e revisao para concurso publico.',
    'start_url': './index.html',
    'scope': './',
    'display': 'standalone',
    'orientation': 'any',
    'background_color': '#d6c4a0',
    'theme_color': COR_FUNDO,
    'lang': 'pt-BR',
    'icons': [
        {'src': 'icone-192.png', 'sizes': '192x192', 'type': 'image/png'},
        {'src': 'icone-512.png', 'sizes': '512x512', 'type': 'image/png'},
        {'src': 'icone-maskable-512.png', 'sizes': '512x512',
         'type': 'image/png', 'purpose': 'maskable'},
    ],
}

SW = '''/* Plataforma de Estudos — service worker. Guarda a pagina e as imagens no aparelho. */
const VERSAO = 'estudos-__VER__';
const ARQUIVOS = __LISTA__;

self.addEventListener('install', e => {
  /* addAll falha inteiro se UM arquivo falhar. Com 100+ imagens isso e
     frequente, entao cada uma vai por conta propria. */
  e.waitUntil(caches.open(VERSAO).then(c =>
    Promise.all(ARQUIVOS.map(a => c.add(a).catch(() => null)))
  ).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== VERSAO).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const ehPagina = req.mode === 'navigate' || req.destination === 'document';
  if (ehPagina) {
    e.respondWith(fetch(req)
      .then(r => { const c = r.clone(); caches.open(VERSAO).then(x => x.put(req, c)); return r; })
      .catch(() => caches.match(req).then(r => r || caches.match('./index.html'))));
  } else {
    e.respondWith(caches.match(req).then(r => r || fetch(req).then(resp => {
      const c = resp.clone(); caches.open(VERSAO).then(x => x.put(req, c)); return resp;
    }).catch(() => r)));
  }
});
'''

CABECA = '''<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="__COR__">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="icone-192.png">
'''

RODAPE = r'''<style>
#appbar{position:fixed;left:0;right:0;bottom:0;z-index:99999;display:none;gap:8px;
 padding:9px 12px;background:#182620;border-top:1px solid #2b3f35;color:#e8f3ee;
 box-shadow:0 -4px 18px rgba(0,0,0,.3);align-items:center;font-size:12.5px}
#appbar.on{display:flex}
#appbar button{border:1px solid #2b3f35;background:transparent;color:inherit;
 border-radius:20px;padding:5px 12px;font:inherit;cursor:pointer}
#appbar button.p{background:#1f9d6b;border-color:#1f9d6b;color:#fff}
#appbar .sp{flex:1}
</style>
<div id="appbar"><span id="appmsg"></span><span class="sp"></span>
 <button id="appok" class="p"></button><button id="appx">depois</button></div>
<script>
(function(){
 var bar=document.getElementById('appbar'), msg=document.getElementById('appmsg'),
     ok=document.getElementById('appok'), x=document.getElementById('appx');
 function mostra(t,r,a){msg.innerHTML=t;ok.textContent=r;bar.classList.add('on');
  ok.onclick=function(){bar.classList.remove('on');a();};
  x.onclick=function(){bar.classList.remove('on');};}
 if('serviceWorker' in navigator){
  navigator.serviceWorker.register('sw.js').then(function(reg){
   reg.addEventListener('updatefound',function(){
    var n=reg.installing; if(!n)return;
    n.addEventListener('statechange',function(){
     if(n.state==='installed'&&navigator.serviceWorker.controller)
      mostra('<b>Versao nova disponivel.</b>','atualizar',function(){location.reload();});
    });});
  }).catch(function(){});
 }
 window.addEventListener('beforeinstallprompt',function(e){
  e.preventDefault(); var d=e;
  mostra('<b>Instalar o app</b> na tela inicial?','instalar',function(){d.prompt();});
 });
 if(navigator.storage&&navigator.storage.persist){
  navigator.storage.persisted().then(function(j){if(!j)navigator.storage.persist();})
   .catch(function(){});
 }
})();
</script>
'''


def main():
    if not os.path.exists(ORIGEM):
        raise SystemExit(f'nao achei {ORIGEM}')
    os.makedirs(SAIDA, exist_ok=True)

    html = io.open(ORIGEM, encoding='utf-8').read()

    # ---- anexos (PDFs, fotos) para a raiz, e o HTML deixa de citar "arquivos/"
    copiadas = []
    if os.path.isdir(IMG):
        for nome in sorted(os.listdir(IMG)):
            o = os.path.join(IMG, nome)
            if os.path.isfile(o):
                shutil.copy2(o, os.path.join(SAIDA, nome))
                copiadas.append(nome)
    antes = len(re.findall(r'"arquivos/', html))
    html = html.replace('"arquivos/', '"')
    depois = len(re.findall(r'"arquivos/', html))

    # ---- cabeca e rodape
    if '<link rel="manifest"' not in html:
        cab = CABECA.replace('__COR__', COR_FUNDO)
        html = html.replace('</title>', '</title>' + chr(10) + cab, 1) \
            if '</title>' in html else cab + html
    html = re.sub(r'</body>\s*</html>\s*$', '', html.rstrip())
    html = html + chr(10) + RODAPE + chr(10) + '</body></html>' + chr(10)

    io.open(os.path.join(SAIDA, 'index.html'), 'w', encoding='utf-8').write(html)
    io.open(os.path.join(SAIDA, 'manifest.json'), 'w', encoding='utf-8').write(
        json.dumps(MANIFEST, ensure_ascii=False, indent=2))

    lista = ['./', './index.html', './manifest.json', './favicon.png',
             './icone-192.png', './icone-512.png', './icone-maskable-512.png']
    lista += ['./' + n for n in copiadas]
    io.open(os.path.join(SAIDA, 'sw.js'), 'w', encoding='utf-8').write(
        SW.replace('__VER__', str(int(os.path.getmtime(ORIGEM))))
          .replace('__LISTA__', json.dumps(lista)))
    faz_icones()

    tot = sum(os.path.getsize(os.path.join(SAIDA, f)) for f in os.listdir(SAIDA))
    n = len(os.listdir(SAIDA))
    print('=' * 70)
    print('APLICATIVO PRONTO')
    print('=' * 70)
    print(f'  pasta            : {SAIDA}')
    print(f'  arquivos         : {n}  ({len(copiadas)} anexos + 7 do app)')
    print(f'  tamanho total    : {tot/1048576:.1f} MB')
    print(f'  links arquivos/  : {antes} antes -> {depois} depois')
    if depois:
        print('  !! ainda sobrou "arquivos/" no HTML — confira antes de publicar')
    print('=' * 70)


if __name__ == '__main__':
    main()
