/* EXEMPLO FICTÍCIO. Resumos em HTML livre. d = disciplina, t = título (é a chave usada pelas aulas e vídeos). */
const RESUMOS = [
  { d: "pt", t: "Crase — quando usar",
    html: "<p>Crase é a junção da preposição <b>a</b> com o artigo <b>a</b>.</p><p><b>Teste rápido:</b> troque a palavra feminina por uma masculina. Se virar <i>ao</i>, tem crase: <i>Fui à escola</i> → <i>Fui ao colégio</i>.</p><p>Não há crase antes de verbo, de palavra masculina nem de pronome de tratamento (com poucas exceções).</p>" },
  { d: "rlm", t: "Porcentagem sem fórmula",
    html: "<p>Porcentagem é fração de 100: <b>30% = 0,30</b>.</p><p>Aumento de 20% = multiplicar por <b>1,20</b>. Desconto de 20% = multiplicar por <b>0,80</b>.</p><p>Dois aumentos seguidos de 10% <b>não</b> dão 20%: 1,10 × 1,10 = 1,21, ou seja, 21%.</p>" },
  { d: "info", t: "Planilhas — funções básicas",
    html: "<p><b>=SOMA(A1:A5)</b> soma o intervalo. <b>=MÉDIA(A1:A5)</b> faz a média.</p><p><b>=SE(A1>=7;\"Aprovado\";\"Reprovado\")</b> testa uma condição.</p><p>O <b>$</b> trava a referência ao copiar a fórmula: <b>$A$1</b>.</p>" },
  { d: "esp", t: "Princípios da Administração Pública",
    html: "<p>O macete é <b>LIMPE</b>: Legalidade, Impessoalidade, Moralidade, Publicidade e Eficiência.</p><p><b>Legalidade</b>: o agente público só faz o que a lei permite.</p>" }
];
