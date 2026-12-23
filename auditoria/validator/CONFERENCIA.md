# Conferência dos avisos do Validator

Triagem dos 5.893 avisos "prováveis" (2.979 linhas) que o Validator tinha dado sobre o AGOT original. Agrupados por comando, valor ou alvo (325 tipos): li uma linha de cada tipo, menos os de cerco e de `FROM` repetido, vistos por amostra, e abri no código os 101 trechos suspeitos. **O Validator não foi rodado de novo**; a conferência depois das correções foi feita pelos scripts da auditoria.

| Padrão | Avisos | Veredito |
|---|---|---|
| Construção ou título usado em `FROM = { FROM = {` nos eventos de cerco e de reparo | 3.469 | Alarme falso: ali `FROM FROM` é a fortaleza, e o Validator supõe um personagem |
| `FROM`, `FROMFROM`, `ROOT_FROM`, `PREV` que ele não conseguiu seguir | 1.291 | Não confirmados: a amostra lida estava certa. O alvo depende de quem chama o evento |
| Comandos que o Validator não conhece (`revoke_allowed`, `combat_rating`, `max_age`, `artifact_type` e outros) | 493 | Alarme falso: o jogo original usa os mesmos |
| Outros | 640 | Lidos um tipo por vez; daqui saíram as correções |

58 dos avisos caíram com as regiões e os eventos já removidos.

## Corrigidos

- **Torneio regional:** os eventos de comida e de festa eram enviados ao reino, não ao anfitrião, e se perdiam (`events/tournament_events.txt`).
- **Rainha do amor e da beleza:** cônjuge e noivo ou noiva não eram avisados da escolha polêmica (duas condições mal encaixadas).
- **Rivalidade Manderly e Peake** não era verificada (`events/roberts_rebellion_events.txt`).
- **Marwyn e a vela de vidro:** a marca do arquimeistre ia para o objeto, não para a pessoa.
- **Julgamento:** a IA covarde passa a levar em conta o medo do anfitrião.
- **Astapor:** a linhagem dos governantes não existia; as das cidades vizinhas, sim. Criada igual à de Yunkai.
- **Brasão de Hollard** apontava para um título que não existe.
- **Dica do mestre construtor**, retratos da coroação, imagem de "jovem e bela" e livro das Nove Viagens: comando ou alvo errado.
- **Hermetismo:** `same_realm = yes` virou `ROOT`; dois `event_target:` dobrados; fator `1..1`.
- **Bancos:** a preferência da IA pelo banco de que é membro agora funciona.
- **Texto do conselho de corte:** a condição de "estou na sua corte" comparava província com pessoa.
- **DLC "Monks and Mystics"** com o nome errado (o jogo a chama de "Mystics").
- 42 comandos com maiúscula fora do padrão. O jogo parece aceitar, mas assim não há dúvida.
- 25 trechos que citavam África, Índia, dominicanos, leis e religiões que o AGOT não tem.

## Aplicados depois, com o "pode" do Arthur (22/12/2026)

- **Bancos falidos:** a verificação roda 10 dias depois de o banco pedir dinheiro aos sócios. Dissolve se a reserva ficar abaixo de 400 e não houver empréstimo a receber. Um banco dissolvido pode ser fundado de novo.
- **Griffin's Roost:** os condados de jure do ducado, sob o mesmo senhor, voltam ao duque.
- **Espada dos Deuses (`HF.24251`):** linhagem criada, com opinião do líder religioso +10, do clero +4 e devoção +0,1 por mês. Só vale para quem segue os Sete.
- **Contrabando:** dono da província endividado aumenta em 1,4 vez o peso do sucesso.

## Correções pequenas aplicadas em seguida

- **Casamento da IA:** o teste de quem já é noivo do escolhido agora funciona.
- **Euron e Balon (`clash_of_kings.91`):** o exército de 4.000 homens surge na capital de Balon.
- **Alquimista contratado:** cultura e religião vêm da província que tem a guilda.
- **Contrabando:** a regência do dono da província também aumenta o peso do sucesso em 1,4 vez.

## Só listado, à espera de teste em jogo

- `events/bankruptcy_events.txt`: influência na sociedade de 0,3 e 0,5. O jogo talvez espere número inteiro.
