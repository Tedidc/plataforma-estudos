/* EXEMPLO FICTÍCIO. Aulas: a camada pedagógica de cada resumo.
   id     = identificador único          d   = disciplina
   edital = true se o tema está no edital res = título do resumo ligado
   t      = título da aula               qt  = temas de questão ligados (campo "t" das questões)
   obj, zero, prof, ex = objetivo, explicação do zero, aprofundamento, exemplo
   dif    = [["aspecto", "certo", "errado"], ...]   peg = pegadinha
   mem    = macete      resolv = como resolver      banca = como a banca cobra
   r30    = resumo de 30 segundos                   fc = flashcards [["pergunta", "resposta"], ...] */
const AULAS = [
  { id: "crase", d: "pt", edital: true, res: "Crase — quando usar", t: "Crase do zero",
    qt: ["Crase"],
    obj: "Saber em 5 segundos se tem crase.", zero: "Crase = preposição a + artigo a.",
    prof: "Casos proibidos e casos facultativos.", ex: "Vou à praia / Vou ao clube.",
    dif: [["Antes de verbo", "nunca", "às vezes"], ["Antes de masculino", "nunca", "sempre"]],
    peg: "\"À distância\" só leva crase quando a distância é determinada.",
    mem: "Trocou por masculino e virou AO? Crase.", resolv: "Faça o teste da troca em cada alternativa.",
    banca: "Costuma trocar a palavra seguinte por um verbo para ver se você cai.",
    r30: "A + A = À. Teste do masculino. Nunca antes de verbo.",
    fc: [["Tem crase antes de verbo?", "Não."], ["Qual o teste rápido?", "Trocar por uma palavra masculina."]] },
  { id: "porcentagem", d: "rlm", edital: true, res: "Porcentagem sem fórmula", t: "Porcentagem do zero",
    qt: ["Porcentagem"],
    obj: "Resolver aumento e desconto sem regra de três.", zero: "30% = 0,30.",
    prof: "Aumentos e descontos sucessivos.", ex: "R$ 200 com 15% de desconto = 200 × 0,85.",
    dif: [["Dois aumentos de 10%", "21%", "20%"]],
    peg: "Aumento seguido de desconto de mesma taxa não volta ao valor inicial.",
    mem: "Aumento: 1 + taxa. Desconto: 1 − taxa.", resolv: "Converta tudo em fator e multiplique.",
    banca: "Gosta de aumento e desconto em sequência.",
    r30: "Porcentagem vira fator; fatores se multiplicam.",
    fc: [["Fator de um desconto de 25%?", "0,75"]] }
];
