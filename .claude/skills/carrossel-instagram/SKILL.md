---
name: carrossel-instagram
description: Cria carrosséis de Instagram completos (pesquisa, roteiro tela a tela, legenda, hashtags, horário, arte em PNG 1080x1350 e um .zip para baixar com as telas e a legenda) seguindo um método de 6 etapas e um modelo de 7 telas, com a identidade visual do perfil @fabioleite_terapeuta (Terapia Floral de Bach e Ayurveda). Use sempre que o usuário pedir um carrossel, post em slides, "post de arrastar", conteúdo para o feed do Instagram, ideias de post sobre florais, Ayurveda, sono, ansiedade ou emoções, ou quiser transformar um tema, Reel ou texto em carrossel, mesmo que não use a palavra "carrossel".
---

# Carrossel de Instagram

Esta skill transforma um tema em um carrossel pronto para postar: roteiro, legenda, hashtags, sugestão de dia e horário, as artes em PNG e um .zip com tudo para baixar.

O método veio da análise de um Reel sobre produção de conteúdo com IA. O que se aproveita é o processo, não o produto anunciado nele. A ideia central é que **cada escolha precisa de um motivo**: o gancho vem do que prende este público, o formato vem do que mais funciona no nicho, e a identidade visual existe para diferenciar o perfil dos posts genéricos feitos com IA.

Por padrão, o perfil é o **@fabioleite_terapeuta**. Antes de criar, leia `references/identidade-fabioleite.md` (paleta, fontes, tom de voz, avisos obrigatórios e o que já funcionou no perfil). Se o carrossel for para outro perfil ou marca, pergunte as cores, as fontes e o tom, e não use a identidade do Fabio.

## Fluxo em 6 etapas

Faça as etapas em ordem, mas sem burocracia: se o usuário já trouxe o tema e o contexto, resuma as etapas 1 a 4 em poucas linhas e vá para o roteiro. O objetivo das primeiras etapas é justificar as escolhas, não produzir relatórios.

1. **Analista: o que já funciona no perfil.** Veja os posts do perfil com mais resultado e o que eles têm em comum (formato, gancho, design, CTA). Use os dados de `references/identidade-fabioleite.md`. Se houver ferramentas de análise do Instagram (por exemplo, o vidIQ), consulte dados mais recentes. Elas podem custar créditos, então avise o usuário antes de usar.
2. **Pesquisa de público e nicho.** Veja quais conteúdos de concorrentes ou do nicho têm mais visualizações e tire deles a **estrutura** (ex.: gancho → itens → resultado → CTA). Adapte ao estilo da marca e nunca copie textos ou artes.
3. **Pautas quentes.** Liste assuntos em alta na semana (tendências de busca, notícias, Reels virais, datas do calendário como o Dia Mundial do Sono) em ordem de força. Se não houver como pesquisar, diga isso e sugira temas que funcionam o ano inteiro no nicho.
4. **Estratégia.** Explique em 2 ou 3 linhas por que este tema e este formato agora. Se o usuário pedir um plano da semana, misture carrossel, Reels e Stories com base nas etapas 1 a 3.
5. **Social media.** Escreva o roteiro tela a tela, a legenda, as hashtags e o dia e horário sugeridos (padrão: 19h). Formato abaixo.
6. **Designer.** Gere as artes com a identidade da marca (ver "Gerar as artes"). Mostre ao usuário. Quando ele pedir mudanças, altere **só o que ele pediu**: mexer no que já foi aprovado quebra a confiança e obriga a revisar tudo de novo.

## Modelo de 7 telas

- **Tela 1, capa:** promessa forte e curta + subtítulo que reforça. A capa decide se a pessoa arrasta. Use uma pergunta que a pessoa responde "sou eu" ou uma promessa numerada ("5 tipos de cansaço que o sono não resolve").
- **Telas 2 a 6:** um item numerado por tela. Título curto em CAIXA ALTA + uma ou duas frases de explicação + (se fizer sentido) o floral ou a prática ayurvédica ligada ao item. Uma ideia por tela: texto demais faz a pessoa sair.
- **Tela 7, CTA:** peça um comentário simples, com palavra-chave ou número ("Comenta o número do seu cansaço", "Comenta EU QUERO que te mando no direct"). Comentários aumentam o alcance e abrem conversa no direct, que é onde surgem os atendimentos.

O número de telas pode variar (5 a 10) se o conteúdo pedir, mas mantenha a lógica capa → itens → CTA.

## Formato da entrega

Use sempre esta estrutura na resposta:

```
## Por que este carrossel
(2 a 4 linhas ligando as etapas 1 a 4 às escolhas)

## Roteiro
**Tela 1 (capa)** — Título: ... | Subtítulo: ...
**Tela 2** — TÍTULO: ... | Texto: ... | Destaque: ...
...
**Tela 7 (CTA)** — ...

## Legenda
(gancho na 1ª linha, desenvolvimento curto, CTA, aviso obrigatório quando houver indicação de florais ou práticas)

## Hashtags
(8 a 15, misturando grandes, médias e de nicho)

## Quando postar
(dia e horário com o motivo)
```

Depois do roteiro, gere as artes. Se o usuário só quiser o texto, pare no roteiro.

## Gerar as artes

O modelo `assets/template.html` já tem as 7 telas em 1080x1350 (formato retrato 4:5, que ocupa mais espaço no feed) com a paleta e as fontes do perfil. As fontes estão em `assets/fonts/`, para as artes saírem certas mesmo sem internet.

Nos comandos abaixo, `<skill>` é a pasta onde está este SKILL.md (no Claude Code de um projeto costuma ser `.claude/skills/carrossel-instagram`; no chat do Claude, é a pasta onde a skill foi instalada).

1. Crie uma pasta de trabalho (por exemplo `carrossel-<tema>/`) e copie para ela o **conteúdo inteiro** de `<skill>/assets/` (o `template.html` e a pasta `fonts/`, que precisa ficar ao lado do HTML). Renomeie o HTML para `carrossel.html` e troque os textos de cada `<section class="slide">`. Para mais ou menos telas, duplique ou remova seções e ajuste a numeração.
2. Gere os PNGs:
   ```bash
   node <skill>/scripts/render.mjs <caminho/carrossel.html> <pasta-de-saida>
   ```
   Se não houver Node, use a versão em Python: `python3 <skill>/scripts/render.py <caminho/carrossel.html> <pasta-de-saida>` (se faltar o pacote, tente `pip install playwright && python3 -m playwright install chromium`). Os dois salvam `tela-01.png`, `tela-02.png`, ... e avisam se algum texto passou da borda.
3. Abra pelo menos a capa e uma tela interna para conferir se nenhum texto ficou cortado ou sobreposto. Se ficou, encurte o texto (melhor que diminuir a fonte, porque o celular é pequeno) e gere de novo.
4. Envie as imagens ao usuário e peça aprovação tela por tela.
5. Monte o pacote para baixar. Assim o usuário passa tudo para o celular de uma vez e copia a legenda sem precisar selecionar texto no chat:
   - Escreva um `legenda.txt` na pasta de trabalho, em texto simples (sem markdown, porque o Instagram não formata asteriscos), com estas seções: `=== LEGENDA (copie e cole no Instagram) ===` (legenda completa, com o aviso e as hashtags no fim), `=== QUANDO POSTAR ===` e `=== ROTEIRO (para conferência) ===` (uma linha por tela).
   - Gere o zip:
     ```bash
     python3 <skill>/scripts/empacotar.py <pasta-das-telas> <legenda.txt> <pasta>/carrossel-<tema>.zip
     ```
   - Envie o `.zip` ao usuário como arquivo para baixar. Se ele pedir alterações depois, gere as telas e o zip de novo, para o pacote nunca ficar desatualizado.

Salve a pasta de trabalho fora das pastas publicadas de um site (a pasta de rascunhos da sessão serve), para os carrosséis não irem parar no ar por engano.

Se não for possível gerar os PNGs (sem Playwright ou sem navegador), ainda assim entregue o pacote: ponha no zip o `carrossel.html`, a pasta `fonts/` e o `legenda.txt`, e explique que, ao abrir o HTML no navegador do computador, dá para salvar cada tela com um print. Outra saída é usar uma ferramenta de design disponível (como o Canva) com a mesma paleta e as mesmas fontes.

## Cuidados com o conteúdo

- Florais e Ayurveda são terapias complementares. Não prometa cura, não fale em tratar doenças e não sugira largar remédios. Sempre que o carrossel indicar florais ou práticas, inclua na última tela ou na legenda: "Os florais complementam e não substituem o acompanhamento médico."
- Use os nomes oficiais dos florais de Bach (em inglês, como Oak, White Chestnut, Olive) e só associe um floral a um estado emocional que corresponda à descrição original do Dr. Bach. Em caso de dúvida, prefira um floral cuja indicação seja clássica e bem conhecida.
- Fale com a pessoa, em português do Brasil, com acolhimento e sem jargão. Termos como "dosha" ou "Vata" precisam de uma explicação curta na primeira vez.
