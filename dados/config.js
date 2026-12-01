/* Configuração da plataforma. Troque pelo seu concurso: nada aqui é obrigatório ser real. */
const CONFIG = {
  titulo: "Estudos para Concurso",               // título da aba do navegador
  marca: "ESTUDOS PARA CONCURSO",                // faixa do topo e do menu
  chave: "estudo_concurso_v1",                   // nome do progresso salvo no navegador

  // Linha que aparece no Painel, embaixo do título
  provaInfo: "Prova objetiva em <b>14/03/2027</b>, domingo, 09h00 às 12h00 · Cidade Exemplo · portões fecham <b>08h30</b>.",

  tempoProva: 180,                               // minutos de prova (padrão do simulado)
  corte: 50,                                     // % mínima para passar
  corteFonte: "Confira o item do edital que define o corte",
  simuladoObs: "Distribuição de treino. Quando sair o anexo do edital com o número oficial de questões por disciplina, ajuste em dados/prova.js (SIM_PADRAO).",
  pendencias: "",                                // aviso opcional na aba Status

  perfis: ["Eu", "Visitante"],                   // quem usa o aparelho (aba Status)

  // Surpresa que aparece UMA vez, quando a pessoa gabarita um simulado inteiro (tudo opcional)
  surpresa: {
    titulo: "Você gabaritou!",
    texto: "<p>Não é sorte. É o estudo de todo dia, as questões refeitas e a paciência de recomeçar.</p><p><b>Parabéns!</b></p>",
    foto: "",                                    // caminho ou URL de uma imagem
    assinatura: ""
  }
};
