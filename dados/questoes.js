/* EXEMPLO FICTÍCIO. Questões escritas para demonstração.
   d  = disciplina        t  = tema (liga a questão à aula pelo campo qt)
   nv = nível 1 fácil, 2 base, 3 difícil (opcional, padrão 2)
   e  = enunciado         a  = 4 alternativas      c = índice da certa (0 a 3)
   cm = comentário de cada alternativa             m = macete
   Questão tirada de prova real: comece o tema com "Prova " (ex.: "Prova Órgão 2025 · Crase").
   Tema com "fora do edital" fica escondido, a não ser que a pessoa escolha ver. */
const QUESTOES = [
  { d: "pt", t: "Crase", nv: 1,
    e: "Em qual frase o acento grave está empregado corretamente?",
    a: ["Começou à chover.", "Fui à reunião de pais.", "Entreguei o livro à ele.", "Vendemos à prazo."], c: 1,
    cm: ["Antes de verbo não há crase.", "Correta: fui ao encontro → fui à reunião.", "Antes de pronome pessoal não há crase.", "Antes de palavra masculina não há crase."],
    m: "Trocou por masculino e virou AO? Crase." },
  { d: "pt", t: "Crase", nv: 2,
    e: "Assinale a alternativa que deve receber o sinal indicativo de crase.",
    a: ["Ficou frente a frente com o chefe.", "Refiro-me a esta proposta.", "Obedeça as normas da casa.", "Andou a cavalo pela fazenda."], c: 2,
    cm: ["Expressão com palavras repetidas não leva crase.", "Antes de pronome demonstrativo \"esta\" não há crase.", "Correta: obedecer a + as normas = às normas.", "Antes de palavra masculina não há crase."],
    m: "Verbo que pede A + palavra feminina com artigo = À." },
  { d: "rlm", t: "Porcentagem", nv: 1,
    e: "Um produto de R$ 200,00 teve desconto de 15%. Qual o novo preço?",
    a: ["R$ 170,00", "R$ 175,00", "R$ 185,00", "R$ 230,00"], c: 0,
    cm: ["Correta: 200 × 0,85 = 170.", "Seria um desconto de 12,5%.", "Seria um desconto de 7,5%.", "Isso é um aumento de 15%."],
    m: "Desconto de x% = multiplicar por (1 − x)." },
  { d: "rlm", t: "Porcentagem", nv: 3,
    e: "Um salário teve aumento de 10% e, no mês seguinte, redução de 10%. Em relação ao valor inicial, o salário final é:",
    a: ["igual", "1% maior", "1% menor", "10% menor"], c: 2,
    cm: ["Aumento e redução de mesma taxa não se anulam.", "O sinal está trocado.", "Correta: 1,10 × 0,90 = 0,99.", "Exagerou na redução."],
    m: "Fatores se multiplicam, não se somam." },
  { d: "info", t: "Planilhas", nv: 1,
    e: "Numa planilha, qual fórmula soma os valores de A1 até A5?",
    a: ["=SOMA(A1;A5)", "=SOMA(A1:A5)", "=A1+A5", "=TOTAL(A1-A5)"], c: 1,
    cm: ["Com ponto e vírgula soma só A1 e A5.", "Correta: dois-pontos indicam o intervalo.", "Soma só as duas células.", "Essa função não existe."],
    m: "Dois-pontos = até. Ponto e vírgula = e." },
  { d: "info", t: "Planilhas", nv: 2,
    e: "Ao copiar a fórmula =B2*$C$1 de D2 para D3, ela vira:",
    a: ["=B3*$C$1", "=B2*$C$2", "=B3*$C$2", "=B2*C1"], c: 0,
    cm: ["Correta: B2 anda uma linha; $C$1 está travada.", "A referência travada não muda.", "$C$1 não muda.", "A fórmula não perde os cifrões."],
    m: "O $ trava o que vem logo depois dele." },
  { d: "esp", t: "Princípios", nv: 1,
    e: "O princípio que exige que o agente público faça apenas o que a lei autoriza é o da:",
    a: ["Publicidade", "Eficiência", "Legalidade", "Moralidade"], c: 2,
    cm: ["Trata da transparência dos atos.", "Trata de resultado e qualidade.", "Correta.", "Trata da ética e da boa-fé."],
    m: "LIMPE: Legalidade primeiro." },
  { d: "esp", t: "Princípios", nv: 2,
    e: "Uma campanha oficial que destaca o nome do prefeito fere principalmente o princípio da:",
    a: ["Impessoalidade", "Legalidade", "Eficiência", "Continuidade"], c: 0,
    cm: ["Correta: a publicidade oficial não pode promover pessoas.", "Não é o foco do caso.", "Não é o foco do caso.", "Não está entre os princípios do LIMPE."],
    m: "Promoveu pessoa? Impessoalidade." }
];
