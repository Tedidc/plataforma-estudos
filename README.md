# Plataforma de Estudos para Concurso Público

App para estudar para **um concurso específico**: o edital vira trilha, cada assunto
tem resumo, aula e flashcards, e as questões comentadas alimentam simulado, caderno
de erros e revisão espaçada.

- **Um arquivo HTML só**, sem servidor e sem framework. Abre direto no navegador.
- **Funciona offline** e instala na tela inicial do celular (PWA).
- O progresso fica salvo no próprio aparelho (`localStorage`).
- O conteúdo fica separado do código, em `dados/*.js`.

**Demonstração:** https://tedidc.github.io/plataforma-estudos/ (com o concurso de exemplo).

> Este repositório traz **só a estrutura**. O concurso, as questões, os resumos e as
> aulas em `dados/` são **fictícios**, escritos só para mostrar o formato.

## O que tem

| Aba | Para quê |
| --- | --- |
| **Questões comentadas** | Filtro por disciplina, nível, situação e fonte; comentário de cada alternativa; macete; **modo difícil** (só provas reais da banca, sem etiqueta de assunto) |
| **Aulas e resumos** | Resumo, aula completa (do zero ao aprofundamento, pegadinha, como a banca cobra), revisão de 30 s, flashcards e videoaulas |
| **Simulado** | Sorteio por disciplina, cronômetro com o tempo da prova, quadro de números, marcar para revisar, nota por disciplina e corte |
| **Caderno de erros** | Tudo que você errou, para refazer |
| **Rotina e revisões** | Cronômetro de estudo, horas por dia e revisão espaçada |
| **Painel** | Contagem regressiva, aproveitamento por disciplina e o ponto mais fraco |
| **Trilha do edital** | O conteúdo programático, tópico por tópico, para marcar o que já estudou |
| **Provas anteriores** | Cadernos da mesma banca para resolver no papel |
| **Pedidos** | Anote dúvidas e ajustes e copie tudo de uma vez para quem cuida do material |
| **Status** | Auditoria do conteúdo por disciplina e sincronização opcional |

E uma **surpresa** configurável que aparece uma única vez, quando a pessoa gabarita um simulado.

## Como funciona

```
dados/config.js     título, data/local da prova, tempo, corte, surpresa
dados/prova.js      data da prova, disciplinas, distribuição do simulado
dados/trilha.js     conteúdo programático do edital
dados/resumos.js    resumos em HTML
dados/aulas.js      aulas ligadas aos resumos e aos temas das questões
dados/videos.js     videoaulas (opcional)
dados/provas.js     provas anteriores da banca (opcional)
dados/questoes.js   banco de questões comentadas
shell.html          o app (telas e lógica), com o marcador /*__DADOS__*/
      │
      ▼  python montar.py
estudo.html         app completo num arquivo só (abre com dois cliques)
      │
      ▼  python preparar_app.py
app/                PWA: index.html + manifest + service worker + ícones + anexos
      │
      ▼  publicar em qualquer hospedagem estática (Cloudflare, Netlify, GitHub Pages)
```

## Começar

Precisa de Python 3.10+. O Node.js é opcional (o `montar.py` usa para conferir a
sintaxe). O `preparar_app.py` desenha os ícones com o Pillow: `pip install pillow`.

```bash
python montar.py          # gera estudo.html com o concurso de exemplo
python preparar_app.py    # gera a pasta app/ pronta para publicar
```

Neste repositório, cada envio para a branch `main` faz isso sozinho e publica o
resultado no GitHub Pages (veja `.github/workflows/pages.yml`).

## Usar com o seu concurso

Mantenha os seus dados **fora** deste repositório:

1. Copie a pasta `dados/` para outro lugar (ex.: `../meu-concurso/`) e edite lá.
   Cada arquivo tem no topo um comentário explicando os campos.
2. Monte apontando para ela: `python montar.py ../meu-concurso`
3. PDFs de provas anteriores e fotos vão na pasta `arquivos/` (fica fora do Git).

**Questões de prova real:** comece o tema com `Prova ` (ex.: `Prova Órgão 2025 · Crase`).
Elas aparecem no filtro "Só provas reais da banca" e no modo difícil.
Tema com `fora do edital` fica escondido, a não ser que a pessoa escolha ver.

**Sincronização entre aparelhos (opcional):** se a página for publicada como
Artifact do Claude, o progresso sincroniza pelo banco do Artifact. Fora dele,
fica só no aparelho.

## Licença

MIT. Veja [LICENSE](LICENSE).
