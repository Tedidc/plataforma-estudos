# Como contribuir

Obrigado por querer ajudar! Dá para contribuir sem ser programador: questões de
exemplo, correção de texto, ideias e relato de erro também contam.

## Por onde começar

- **Tarefas para iniciantes:** veja as issues com a etiqueta
  [good first issue](https://github.com/Tedidc/plataforma-estudos/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
  Comente na issue que vai pegar, para ninguém fazer em dobro.
- **Achou um erro ou tem uma ideia?** Abra uma [issue](https://github.com/Tedidc/plataforma-estudos/issues/new/choose).
- **Dúvida?** Pode perguntar na própria issue. Não existe pergunta boba.

## Rodar na sua máquina

Precisa de Python 3.10+ (e, de preferência, Node.js, para conferir a sintaxe).

```bash
git clone https://github.com/SEU-USUARIO/plataforma-estudos.git
cd plataforma-estudos
python montar.py        # gera estudo.html: abra com dois cliques no navegador
```

Mudou alguma coisa? Rode `python montar.py` de novo e recarregue a página.
Para testar o app instalável: `pip install pillow` e `python preparar_app.py`.

## Onde fica cada coisa

| Arquivo | O que é |
| --- | --- |
| `shell.html` | O app inteiro: HTML, CSS e JavaScript puro, sem framework |
| `dados/*.js` | O conteúdo do concurso de exemplo (fictício) |
| `montar.py` | Junta o `shell.html` com os `dados/` e gera o `estudo.html` |
| `preparar_app.py` | Transforma o `estudo.html` no app instalável (pasta `app/`) |

## Mandar a sua mudança

1. Faça um *fork* do repositório e crie uma branch: `git checkout -b minha-melhoria`.
2. Faça a mudança e confira:
   - `python montar.py` termina com `node --check: OK`;
   - você abriu o `estudo.html` e usou a parte que mudou, sem erro no console do navegador.
3. Abra o *pull request* explicando o que mudou e por quê. Print ajuda muito.

## Combinados

- **Nada de dado real ou pessoal.** O conteúdo de `dados/` é fictício e deve continuar
  assim. Questões de exemplo novas precisam ser escritas por você.
- **Sem framework e sem dependência nova** no app: ele precisa continuar sendo um HTML
  só, que abre offline.
- **Textos em português do Brasil**, curtos e diretos, como no resto do app.
- Mudanças pequenas e focadas são revisadas mais rápido do que uma mudança enorme.
- Usou IA para escrever o código? Tudo bem, desde que você tenha lido, entendido e
  testado o que está mandando.

Ao contribuir, você concorda que a sua contribuição sai sob a [licença MIT](LICENSE)
do projeto.
