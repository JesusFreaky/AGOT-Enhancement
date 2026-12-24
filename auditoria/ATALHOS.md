# Atalhos e visual do Vanilla Enhancement

Nada daqui foi testado em jogo. 110 atalhos trocados por `ferramentas/atalhos.py`.

## Onde não seguimos o VE

- `character_selection.gui` / character_selection / button_close: janela com campo de busca: continua Esc
- `buildview.gui` / build_buildings_view / raise_levy: atalho proprio do AGOT (Shift+L)
- `buildview.gui` / build_buildings_view / raise_ships: atalho proprio do AGOT (Shift+K)
- `ledger.gui` / ledger / prev: setas do CK2 original
- `ledger.gui` / ledger / next: setas do CK2 original
- `title_history.gui` / title_history_view / cancel_button: Esc do CK2 original
- `unitpanel.gui` / unitpanel / toggle_looter_button: atalho do CK2 original
- `main.gui` / main / icon_topbar_technology: o AGOT tirou o F5 da tecnologia

Renomear título, dinastia e salvar jogo continuam com Enter, como no VE.

## Atenção

- C confirma também as janelas gerais de confirmação e as de interação com personagem. Z recusa ou fecha; Esc deixou de fechar essas janelas.
- Em `domestic_diplomacy.gui`, `defaultpopup` e `unitpanel.gui`, a mesma tecla aparece em dois botões, igual ao VE.
- Baixar tropas, baixar navios e assaltar cerco pedem Shift (Z, C e C maiúsculos).

## Ações sem volta e a tecla C (proposta, nada aplicado)

Lista tirada dos textos de confirmação do jogo. Qual janela cada ação abre é decidido pelo executável, então falta conferir no jogo.

- Títulos: destruir, usurpar, revogar, criar.
- Tropas: dispensar unidade, regimento, todas as unidades, séquitos, tropas e frotas de evento.
- Reino: mudar a capital (alguns governos só uma vez na vida), mudar lei de sucessão, mudar de posição no conselho.
- Pessoal: destruir artefato, sair da sociedade, abandonar ambição, trama ou foco.
- Obras: cancelar construção, melhoria ou restauração de maravilha, sem devolver o ouro.
- Jogo: apagar save, gravar por cima de save, abandonar a partida, voltar ao menu, sair.

O atalho pertence à janela, não à ação. Não dá para mudar a tecla de uma ação só: mudar em `DefaultConfirm` ou `BigConfirm` muda em tudo que usa aquela janela. Proposta: no teste, anotar qual janela cada ação abre (`BigConfirm` é maior). Se as graves caírem em `BigConfirm`, voltar só ela para Enter; se não, manter igual ao VE.

## Visual

Fontes (1,4 MB), tooltip, cores de texto e 62 ícones coloridos (0,5 MB). Ícones de religião e os que o AGOT já tem não mudaram. Molduras, fundos e telas grandes ficaram de fora.

## Tabela

| Arquivo | Janela | Botão | Antes | Agora |
|---|---|---|---|---|
| buildview.gui | build_buildings_view | prev_province | b | z |
| buildview.gui | build_buildings_view | next_province | n | b |
| characterinteraction.gui | interactionwindow | AgreeButton | ENTER | c |
| characterinteraction.gui | interactionwindow | DeclineButton | ESCAPE | z |
| characterinteraction.gui | interactionwindowthirdcharacter | AgreeButton | ENTER | c |
| characterinteraction.gui | interactionwindowthirdcharacter | DeclineButton | ESCAPE | z |
| characterinteraction.gui | interactionwindowtwocharacters | AgreeButton | ENTER | c |
| characterinteraction.gui | interactionwindowtwocharacters | DeclineButton | ESCAPE | z |
| characterinteraction.gui | interactionwindowtitle | AgreeButton | ENTER | c |
| characterinteraction.gui | interactionwindowtitle | DeclineButton | ESCAPE | z |
| defaultdialog.gui | defaultdialog | AgreeButton | ENTER | c |
| defaultdialog.gui | defaultdialog | DeclineButton | ESCAPE | z |
| defaultdialog.gui | defaultconfirm | AgreeButton | ENTER | c |
| defaultdialog.gui | defaultconfirm | DeclineButton | ESCAPE | z |
| defaultdialog.gui | defaultconfirm_consideration | AgreeButton | ENTER | c |
| defaultdialog.gui | defaultconfirm_consideration | DeclineButton | ESCAPE | z |
| defaultdialog.gui | bigconfirm | AgreeButton | ENTER | c |
| defaultdialog.gui | bigconfirm | DeclineButton | ESCAPE | z |
| defaultdialog.gui | bigconfirm_consideration | AgreeButton | ENTER | c |
| defaultdialog.gui | bigconfirm_consideration | DeclineButton | ESCAPE | z |
| defaultdialog.gui | endgamedialog | AgreeButton | - | c |
| defaultdialog.gui | chronicledialog | AgreeButton | ESCAPE | c |
| defaultdialog.gui | chronicledialog | PreviousPage | - | b |
| defaultdialog.gui | chronicledialog | NextPage | - | n |
| defaultdialog.gui | defaultinfodialog | AgreeButton | ESCAPE | c |
| defaultdialog.gui | shieldedinformationdialog | AgreeButton | ENTER | c |
| defaultdialog.gui | defaultpopup | AgreeButton | ENTER | c |
| defaultdialog.gui | defaultpopup | DeclineButton | ESCAPE | z |
| defaultdialog.gui | defaultpopup | CenterOK | ENTER | c |
| defaultdialog.gui | eulaconfirm | AgreeButton | ENTER | c |
| defaultdialog.gui | eulaconfirm | DeclineButton | ESCAPE | z |
| defaultdialog.gui | continuefailed | AgreeButton | ENTER | c |
| defaultdialog.gui | continuefailed | DeclineButton | ESCAPE | z |
| domestic_court.gui | domestic_court_tabs | toggle_council_jobs_view | - | 1 |
| domestic_court.gui | domestic_court_tabs | toggle_honorary_titles_view | - | 2 |
| domestic_court.gui | domestic_court_tabs | toggle_my_council_view | - | 3 |
| domestic_court.gui | domestic_court_tabs | toggle_liege_council_view | - | 4 |
| domestic_court.gui | honorary_titles_view | toggle_show_commanders_only | - | x |
| domestic_court.gui | honorary_titles_view | toggle_auto_assign_commanders | - | v |
| domestic_diplomacy.gui | select_two_characters | execute_other | - | c |
| domestic_diplomacy.gui | select_one_character | execute_other | - | c |
| domestic_diplomacy.gui | action_with_text | execute_other | - | c |
| domestic_diplomacy.gui | selection_action | execute_other | - | c |
| domestic_dynastic.gui | dynastic_view | tab_1 | - | 1 |
| domestic_dynastic.gui | dynastic_view | tab_6 | - | 2 |
| domestic_dynastic.gui | dynastic_view | tab_2 | - | 3 |
| domestic_dynastic.gui | dynastic_view | tab_3 | - | 4 |
| domestic_dynastic.gui | dynastic_view | tab_4 | - | 5 |
| domestic_dynastic.gui | dynastic_view | tab_5 | - | 6 |
| domestic_dynastic.gui | dynastic_view | button_rename | - | 8 |
| domestic_dynastic.gui | dynastic_view | button_realmtree | - | 9 |
| domestic_dynastic.gui | dynastic_view | button_treasury | - | 7 |
| domestic_factions.gui | factions_window | create_faction_button | - | x |
| domestic_factions.gui | possible_factions_window | cancel_button | - | z |
| domestic_law.gui | tabs_window | tab_inheritance | - | 1 |
| domestic_law.gui | tabs_window | tab_realm | - | 2 |
| domestic_law.gui | tabs_window | tab_obligations | - | 3 |
| domestic_law.gui | tabs_window | tab_council | - | 4 |
| domestic_law.gui | inheritance_view | view_electors | - | v |
| domestic_military.gui | domestic_military | retinues_tab | - | 1 |
| domestic_military.gui | domestic_military | armies_tab | - | 2 |
| domestic_military.gui | domestic_military | navies_tab | - | 3 |
| domestic_military.gui | mnm_tabs | tab_vassals | - | 4 |
| domestic_military.gui | mnm_tabs | tab_merc | - | 5 |
| domestic_military.gui | mnm_tabs | tab_holy | - | 6 |
| domestic_military.gui | mnm_tabs | tab_allied_orders | - | 7 |
| domestic_overview.gui | domestic_overview | claimants_title | - | 1 |
| domestic_overview.gui | domestic_overview | title_history | - | 2 |
| domestic_overview.gui | vassal_listing | filter_de_jure | - | x |
| domestic_plots.gui | my_plots | auto_invite_plotters_checkbox | - | v |
| domestic_plots.gui | my_plots | invite_button | - | x |
| domestic_plots.gui | domestic_plots | tab_1 | - | 1 |
| domestic_plots.gui | domestic_plots | tab_2 | - | 3 |
| domestic_plots.gui | domestic_plots | tab_3 | - | 2 |
| domestic_plots.gui | domestic_plots | tab_4 | - | 4 |
| domestic_plots.gui | domestic_plots | auto_stop_plot_checkbox | - | v |
| domestic_plots.gui | available_plots_window | cancel_button | - | z |
| domestic_religion.gui | domestic_religion_title_cardinal | back_button | - | z |
| domestic_societies.gui | domestic_societies | members_button | - | 2 |
| domestic_societies.gui | domestic_societies | society_list_button | - | 1 |
| domestic_treasury.gui | displayed | button_equip | - | c |
| dynasty_tree.gui | dynastytree | ToggleFullscreen | - | v |
| dynasty_tree.gui | realmtree | ToggleFullscreen | - | v |
| end_of_combat.gui | endoflandcombatpopup | GOTO | g | z |
| end_of_combat.gui | endoflandcombatpopup | OK | ENTER | c |
| end_of_siege.gui | endofsiegepopup | GOTO | g | z |
| end_of_siege.gui | endofsiegepopup | OK | ENTER | c |
| eventwindow.gui | eventwindowletter | Message_GoTo | - | z |
| eventwindow.gui | eventwindowletter | Message_Ok | - | c |
| focusview.gui | focus_view | select_button | - | c |
| focusview.gui | focus_view | Exit | ESCAPE | z |
| game_rules.gui | game_rules_window | features_button | - | c |
| game_rules.gui | game_rules_window | back_button | ESCAPE | z |
| hints.gui | hints_splash_screen | button_next | ESCAPE | c |
| hints.gui | hints_splash_screen_2 | button_close | ESCAPE | c |
| hints.gui | hints_splash_screen_2 | button_gamerules | - | z |
| province.gui | province | button_raise_levy | z | Z |
| province.gui | province | button_raise_ships | c | C |
| province.gui | province | make_crown_focus | - | b |
| province.gui | province | take_province_order_button | - | v |
| province.gui | siege_window | assault | c | C |
| province.gui | province | province_extend | - | x |
| succession.gui | succession | proceed_button | ESCAPE | c |
| unitpanel.gui | unitpanel | select_unit_button | - | v |
| unitpanel.gui | unitpanel | attach_order_button | - | m |
| unitpanel.gui | short_unitpanel | splitinhalfbutton | n | - |
| unitpanel.gui | single_unitpanel | expand_flank_designer | - | n |
| unitpanel.gui | navy_list_entry | transferbutton | - | b |
| unitpanel.gui | reorg_entry | transferbutton | - | b |
| unitpanel.gui | reorg_entry_right | transferbutton | - | z |
