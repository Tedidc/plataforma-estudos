/* EXEMPLO FICTÍCIO. Data da prova, disciplinas e distribuição padrão do simulado. */

/* Data e hora da prova (contagem regressiva do topo e do Painel) */
const PROVA = new Date("2027-03-14T09:00:00-03:00");

/* Disciplinas. A chave (pt, rlm...) é usada em todos os outros arquivos no campo "d".
   Cores disponíveis: var(--pt), var(--rlm), var(--info), var(--psi)
   Etiquetas:         tag-pt,    tag-rlm,    tag-info,    tag-psi */
const DISC = {
  pt:   { nome: "Língua Portuguesa",          cor: "var(--pt)",   tag: "tag-pt" },
  rlm:  { nome: "Raciocínio Lógico",          cor: "var(--rlm)",  tag: "tag-rlm" },
  info: { nome: "Noções de Informática",      cor: "var(--info)", tag: "tag-info" },
  esp:  { nome: "Conhecimentos Específicos",  cor: "var(--psi)",  tag: "tag-psi" }
};

/* Quantas questões de cada disciplina o simulado sorteia por padrão */
const SIM_PADRAO = { pt: 10, rlm: 5, info: 5, esp: 20 };
