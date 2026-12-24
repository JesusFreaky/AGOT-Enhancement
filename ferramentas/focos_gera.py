"""Gera ferramentas/fontes/focos.txt (acoes e eventos de foco, ambicoes). Uso, na raiz: python ferramentas/focos_gera.py; depois python -B ferramentas/compila.py focos"""
import re
out=[]
ev=[]
def E(i,pic,desc,opts,trig='',imm='',hide=False):
    s='character_event = {\n\tid = af.%d\n'%i
    if desc: s+='\tdesc = <<%s>>\n\tpicture = GFX_%s\n\tborder = GFX_event_normal_frame_economy\n'%(desc,pic)
    s+='\tis_triggered_only = yes\n'
    if trig: s+='\ttrigger = {\n'+''.join('\t\t%s\n'%x for x in trig.split('|'))+'\t}\n'
    if imm: s+='\timmediate = {\n'+''.join('\t\t%s\n'%x for x in imm.split('|'))+'\t}\n'
    for o in opts:
        n,ef,ai=o[0],o[1],o[2] if len(o)>2 else '10';tr=o[3] if len(o)>3 else ''
        paga=lambda q:max([int(x) for x in re.findall(r'(?:^|\|)wealth = -(\d+)',q[1])]+[0])
        if paga(o) and any(not paga(q) and len(q)<4 for q in opts) and 'wealth =' not in tr: tr=('wealth = %d '%paga(o)+tr).strip()
        s+='\toption = {\n\t\tname = <<%s>>\n'%n
        if tr: s+='\t\ttrigger = { %s }\n'%tr
        f,*mods=ai.split('|')
        s+='\t\tai_chance = { factor = %s%s }\n'%(f,''.join(' modifier = { factor = %s }'%m for m in mods))
        s+=''.join('\t\t%s\n'%x for x in ef.split('|') if x)
        s+='\t}\n'
    ev.append(s+'}\n')
POOR='0 NOT = { wealth = 100 }'
def mod(n,y=5): return 'add_character_modifier = { name = %s years = %d }'%(n,y)
def ch(p,e): return 'random = { chance = %d %s }'%(p,e)
def later(i,d,r=0): return 'hidden_tooltip = { character_event = { id = af.%d days = %d random = %d } }'%(i,d,r) if r else 'hidden_tooltip = { character_event = { id = af.%d days = %d } }'%(i,d)
def tt(t): return 'custom_tooltip = { text = <<%s>> }'%t
# ---- GOVERNO: peticoes 100-105
E(100,'evt_throne_room','The doors are open, and they have been queuing since before it was light. A woman has brought a goose, in case that helps. Your steward has a list. He reads you the top name on it.',[
 ('Send them in',"hidden_tooltip = {|\trandom_list = {|\t\t25 = { trigger = { NOT = { has_character_flag = af_case_1 } } set_character_flag = af_case_1 character_event = { id = af.101 days = 1 } }|\t\t25 = { trigger = { NOT = { has_character_flag = af_case_2 } } set_character_flag = af_case_2 character_event = { id = af.102 days = 1 } }|\t\t25 = { trigger = { NOT = { has_character_flag = af_case_3 } } set_character_flag = af_case_3 character_event = { id = af.103 days = 1 } }|\t\t25 = { trigger = { NOT = { has_character_flag = af_case_4 } } set_character_flag = af_case_4 character_event = { id = af.104 days = 1 } }|\t}|}")],
 imm='if = { # ja ouviu todos: recomeca|\tlimit = { has_character_flag = af_case_1 has_character_flag = af_case_2 has_character_flag = af_case_3 has_character_flag = af_case_4 }|\tclr_character_flag = af_case_1|\tclr_character_flag = af_case_2|\tclr_character_flag = af_case_3|\tclr_character_flag = af_case_4|}')
E(101,'evt_peasants','A bridge has fallen down. The village on the one bank says that the village on the other bank should mend it, since they use it more. The other bank says the same. They have been standing in front of you for an hour, and it has come out that they are all cousins.',[
 ('Half the timber from each, and I will send the nails','wealth = -10|'+mod('af_fair_hearing'),'60'),
 ('Whoever mends it may charge a toll','wealth = 15|prestige = -10','30|3 trait = greedy'),
 ('Let them swim','prestige = -25|'+ch(40,'add_trait = arbitrary'),'5|4 trait = cruel')])
E(102,'evt_judged_by_ruler','He took a deer out of your wood. He does not deny it. He says that it was looking at him. There are six children behind him, arranged by height, and you have the feeling that somebody arranged them.',[
 ('He can work it off as a forester. He clearly knows where the deer are',mod('af_fair_hearing')+'|'+ch(25,'change_stewardship = 1'),'50|2 trait = just'),
 ('The law says a hand','prestige = 25|'+ch(40,'add_trait = cruel'),'20|3 trait = cruel|0 trait = kind'),
 ('Was it a good deer?','piety = 15|prestige = -10','30|2 trait = kind')])
E(103,'evt_courtiers_talking','The goose was not a gift. It is the evidence. It belongs to her, she says, and it goes to her neighbour every evening of its own accord, and he feeds it, and now he says it is his. The goose has gone to sleep on your steward\'s foot.',[
 ('Put it down between them, and let it choose',tt('It chooses the steward.')+'|'+mod('af_fair_hearing'),'60'),
 ('The one who feeds it, owns it','prestige = 15','20'),
 ('I will have it for supper, and they can both go home','prestige = -15|'+ch(30,'add_trait = gluttonous'),'10|4 trait = gluttonous')])
E(104,'evt_peasants','He fought for your father, he says, and he has the leg to prove it, or rather he hasn\'t. He was promised a field. Nobody wrote it down. Your steward is shaking his head at you, very slightly, over the old man\'s shoulder.',[
 ('Then we had better write it down now','wealth = -20|'+mod('af_fair_hearing')+'|'+ch(30,'add_trait = charitable'),'50|2 trait = kind|'+POOR),
 ('A place by the fire, and his supper, for as long as he lives','wealth = -5|piety = 25','40'),
 ('Nobody wrote it down','prestige = -25','10|3 trait = greedy')])
# ---- NEGOCIOS: navio 110-114
E(110,'evt_merchant_ship_at_sea_republic','The captain has all her own teeth, which in a captain means either great skill or great caution. She will go wherever you like. It is your money that will be getting wet.',[
 ('Wool to Braavos. It is dull, and it sells','wealth = -40|'+tt('Safe, and a modest profit.')+'|'+later(111,240,60),'50'),
 ('Go to Volantis, and come back with pepper','wealth = -80|'+tt('Twice the profit, and a fair chance of never seeing the ship again.')+'|hidden_tooltip = { random_list = { 65 = { character_event = { id = af.112 days = 360 random = 90 } } 35 = { character_event = { id = af.113 days = 300 random = 90 } } } }','30|2 trait = brave|0 NOT = { wealth = 200 }','wealth = 80'),
 ('Buy grain, as much as she can carry, and store it here','wealth = -50|'+tt('No profit. In half a year your capital has a reserve against winter.')+'|'+later(114,180,30),'20','capital_scope = { NOT = { has_province_modifier = small_winter_reserve } NOT = { has_province_modifier = large_winter_reserve } }'),
 ('Not this year','','5')],trig='wealth = 40')
E(111,'evt_merchant_ship_at_sea_republic','She is back, and on the day she said. There was some fog. That is the whole of her report. The wool has turned into a small heavy box, and she would like you to count it in front of her.',[
 ('Count it. Give her some of it back','wealth = 65|'+mod('af_good_credit'),'60'),
 ('Count it twice','wealth = 75','40|3 trait = greedy')])
E(112,'evt_merchant_ship_at_sea_republic','You could smell the ship before you could see it. The whole harbour is sneezing. She lost two men and a mast, and got off a sandbank by singing, she says, though you may have misheard that. There is a parrot. It is yours. It was in the contract.',[
 ('Look after the families of the two men','wealth = 150|'+mod('af_good_credit')+'|'+ch(25,'change_stewardship = 1'),'60'),
 ('What does the parrot say?','wealth = 170|'+tt('It says something in Volantene. A man on the quay goes very red.'),'40')])
E(113,'evt_reaving_ship_lost','A cask came ashore, and part of a hatch. Nobody will say for certain. Your steward has stopped writing in one particular book, and closed it, and put it under the others. You find that you keep remembering how good her teeth were.',[
 ('Pay the crew\'s families what they would have earned','wealth = -15|piety = 50|'+mod('af_good_credit'),'50|2 trait = charitable'),
 ('Light a lamp in the harbour tower. Keep it lit','piety = 25|'+ch(20,'add_trait = stressed'),'50')])
E(114,'evt_market','Sacks, and sacks behind the sacks. The cellar has been swept twice, and three cats have been taken on. Your steward goes down every evening with a candle to look at it all. He says that he is counting. He isn\'t counting.',[
 ('Go down there and look at it with him','capital_scope = { add_province_modifier = { name = small_winter_reserve duration = -1 } }|prestige = 25')])
# ---- TEOLOGIA: vigilia 120-122
s='''character_event = {
	id = af.120
	picture = GFX_evt_secluded_in_prayer
	border = GFX_event_normal_frame_religion
	is_triggered_only = yes
	desc = {
		text = <<Seven candles, and seven faces, and a stone floor. The Stranger has no candle. Somebody has forgotten it, or has not liked to. You have until morning.>>
		trigger = { has_knighthood_religion_trigger = yes }
	}
	desc = {
		text = <<There is no roof here, and nothing to kneel on but leaves. The face in the tree has been weeping red since before anybody had a name for your house. Nobody has told you what to say. That is the difference, your grandmother used to tell you. With these ones, you listen.>>
		trigger = { religion_group = pagan_group NOT = { has_knighthood_religion_trigger = yes } }
	}
	desc = {
		text = <<You have sent the others away. There is only the place, and the dark, and the thing in the dark that you were taught to pray to. You are to stay awake until morning. It has been a long time since you did anything for a whole night.>>
		trigger = { NOR = { has_knighthood_religion_trigger = yes religion_group = pagan_group } }
	}
	option = {
		name = <<Ask for something>>
		ai_chance = { factor = 30 modifier = { factor = 2 trait = ambitious } }
		piety = 15
		hidden_tooltip = { character_event = { id = af.121 days = 1 } }
	}
	option = {
		name = <<Say what I have done>>
		ai_chance = { factor = 40 modifier = { factor = 2 trait = honest } }
		piety = 30
		hidden_tooltip = { character_event = { id = af.122 days = 1 } }
	}
	option = {
		name = <<Say nothing. Try to hear>>
		ai_chance = { factor = 30 modifier = { factor = 2 trait = patient } }
		piety = 20
		random_list = {
			25 = { change_learning = 1 }
			25 = { remove_trait = stressed }
			50 = { add_character_modifier = { name = af_quiet_mind years = 5 } }
		}
	}
}
'''
ev.append(s)
E(121,'evt_secluded_in_prayer','Nothing answered. Of course it didn\'t. But it was a long night, and somewhere in the middle of it you heard yourself ask, out loud, and it was not what you had meant to ask for at all.',[
 ('Then that is what I want',mod('af_drive'),'60'),
 ('Forget that I said it','prestige = 15|'+ch(20,'add_trait = cynical'),'40')])
E(122,'evt_secluded_in_prayer','It took a good deal longer than you had expected. You had thought that there were three or four things. You left out one of them, and then towards dawn you went back and put it in.',[
 ('Go home, and put one of them right','remove_trait = stressed|'+mod('af_quiet_mind')+'|'+ch(20,'add_trait = humble'),'70'),
 ('Go home, and sleep','piety = 20','30')])
# ---- GUERRA: revista 130-132
E(130,'evt_manage_troops','They have turned out, most of them, and are standing in something that is nearly a line. One has brought a scythe. One has brought his mother, who wants a word with you. They will be here for three days, and you have to do something with them.',[
 ('Drill, from dawn to dusk',mod('af_drilled',3)+'|'+ch(25,'change_martial = 1')+'|prestige = -10','50'),
 ('Feed them well, and learn their names','wealth = -25|'+mod('af_knows_names')+'|prestige = 25','30|2 trait = gregarious|'+POOR),
 ('Split them in two, and let them fight it out with sticks',later(131,2),'20|2 trait = brave')])
E(131,'evt_dueling_knights_hf','The left side was winning until the woman joined in. There are a good many bruises, and one broken nose, and everybody in both halves will be telling this for years. The scythe is in a tree. Nobody saw how.',[
 ('Ask her if she would like to be a sergeant',mod('af_drilled',3)+'|'+mod('af_knows_names'),'60'),
 ('Work out how the left side lost',ch(40,'change_martial = 1')+'|prestige = 15','40')])
# ---- FAMILIA: mesa 140-143
E(140,'evt_feast','You have not had all of them at one table since the last funeral. You have put some thought into who sits by whom. It is rather like planning a siege, except that everybody is already inside.',[
 ('Seat the ones who quarrel next to each other','wealth = -15|'+tt('They will either make it up, or they won\'t.')+'|hidden_tooltip = { random_list = { 60 = { modifier = { factor = 1.5 diplomacy = 10 } character_event = { id = af.141 days = 1 } } 40 = { character_event = { id = af.142 days = 1 } } } }','40'),
 ('Seat them as far apart as the hall allows','wealth = -15|any_dynasty_member = {|\tlimit = { is_close_relative = ROOT is_alive = yes }|\topinion = { who = ROOT modifier = opinion_pleased years = 5 }|}','60')])
E(141,'evt_feast','It was the pudding that did it. Somebody said that it was like the ones at the old house, and somebody else said that it wasn\'t, and then all of them were talking at once, about the old house, and the dog, and the year that the roof came in. You sat at the end and did not say anything. You did not want to put them off.',[
 ('Keep the recipe',mod('af_full_table')+'|any_dynasty_member = {|\tlimit = { is_close_relative = ROOT is_alive = yes }|\topinion = { who = ROOT modifier = opinion_happy years = 5 }|}')])
E(142,'evt_council_quarrelling','It began with the salt. By the end it was about a horse that was sold before you were born. One of them is standing on the bench. The musicians have very tactfully started to play something loud.',[
 ('Stand on the table, and shout louder','prestige = -15|'+mod('af_full_table',2),'40'),
 ('Take the children out to look at the stars','piety = 15|any_child = {|\tlimit = { is_alive = yes }|\topinion = { who = ROOT modifier = opinion_happy years = 10 }|}','60')])
# ---- ERUDICAO: cidadela 150-153
E(150,'evt_library','You have a clean sheet, a good pen, and the ear of the Citadel, for as long as it takes one archmaester to lose interest. You had better make it one question.',[
 ('What do they do for a fever that will not break?','wealth = -10|'+later(151,90,40),'35'),
 ('How long will the winter be?','wealth = -10|'+later(152,90,40),'35'),
 ('What is in the books that you do not lend?','wealth = -10|'+later(153,90,40),'30|2 trait = cynical|2 trait = curious' if False else '30|2 trait = cynical')])
E(151,'evt_recieve_letter','Four pages, in a very small hand. Willow bark, clean water, and keep the leeches off. He has underlined "clean water" twice, so hard that the pen has gone through. At the bottom he asks you, a little shyly, to write and say if anybody lives.',[
 ('Give it to the healer. Write back in the spring',ch(30,'change_learning = 1')+'|'+mod('af_learned'),'70'),
 ('Have copies made, and send them round the villages','wealth = -15|piety = 25|'+mod('af_learned'),'30|'+POOR)])
E(152,'evt_recieve_letter','They have measured the days, and weighed the snow, and compared the opinions of nine archmaesters, two of whom are not speaking. In conclusion, they do not know. "But I have bought another blanket," he adds.',[
 ('Buy grain','wealth = -25|'+tt('Your capital has a small reserve against winter.')+'|capital_scope = { add_province_modifier = { name = small_winter_reserve duration = -1 } }','50|'+POOR,'capital_scope = { NOT = { has_province_modifier = small_winter_reserve } NOT = { has_province_modifier = large_winter_reserve } }'),
 ('Buy a blanket',mod('af_learned'),'50')])
E(153,'evt_open_book_hf','No letter came. A boy came, with a cold, and a book sewn into the lining of his coat. He does not know what it is, and does not want to. You are to send it back by the next moon. On the first page, in a neat old hand, somebody has written: this is not true. Under it, in a different hand: it is.',[
 ('Read it at night, with the door barred',ch(60,'change_learning = 1')+'|'+ch(20,'change_intrigue = 1')+'|'+ch(20,'add_trait = stressed'),'70'),
 ('Send it back unread. Send the boy home in a better coat','wealth = -5|piety = 25|'+mod('af_learned'),'30|2 trait = honest')])
# ---- Vinte eventos do sorteio
P=[]
def Y(i,foc,pic,desc,opts,extra=''):
    P.append(i)
    E(i,pic,desc,opts,trig='has_focus = focus_%s|is_adult = yes|prisoner = no|is_incapable = no|in_command = no|NOT = { has_character_flag = do_not_disturb }%s|OR = {|\tNOT = { has_character_flag = af_seen_%d }|\thad_character_flag = { flag = af_seen_%d days = 3650 }|}'%(foc,'|'+extra if extra else '',i,i),
      imm='clr_character_flag = af_seen_%d|set_character_flag = af_seen_%d'%(i,i))
Y(201,'rulership','evt_council','Your steward has made a small mistake in the accounts, and has come to tell you about it himself. He has worked for you for a long time. It is in your favour, and has been for six years.',[
 ('Pay it back, quietly','wealth = -20|'+mod('af_fair_hearing'),'50|2 trait = honest|'+POOR),('What mistake?','wealth = 10|'+ch(25,'add_trait = deceitful'),'50|2 trait = greedy')])
Y(202,'rulership','evt_peasants','You rode out in a plain cloak, to hear what they say about you. They hardly say anything about you. Mostly they talk about the weather, and a man called Hob. You sat in the corner for two hours. You have started to form an opinion about Hob.',[
 ('Go back next week',ch(40,'change_stewardship = 1')+'|prestige = 10','60'),('Tell them who I am','prestige = 30|'+tt('It goes very quiet. Hob, it turns out, was sitting next to you.'),'40|2 trait = proud')])
Y(203,'business','evt_market','A man is selling a powder that turns water sweet, cures warts, and keeps off wolves. He has sold forty packets this morning. You have tasted it. It is chalk.',[
 ('Run him out of the market','prestige = 20|'+mod('af_good_credit'),'50|2 trait = just'),('Ask how he does it, and take a tenth','wealth = 20|'+ch(25,'add_trait = greedy'),'30|3 trait = greedy'),('Well, there have been no wolves','prestige = 5','20')])
Y(204,'business','evt_council_agreement','The weaver wants a loan for a second loom. She has done the sums on the back of her hand, and she has done them right. Her husband, beside her, is very much against it. He has not done any sums.',[
 ('Lend her the money','wealth = -25|hidden_tooltip = { character_event = { id = af.230 days = 700 random = 200 } }|'+tt('You may see it again, in two years or so.'),'60|'+POOR),('Lend it if he agrees',tt('He does not agree.')+'|prestige = 5','40')])
E(230,'evt_market','There are four looms now. She has paid it all back, with something over, and brought you a length of cloth in a blue that you have never seen before. Her husband carried it. He tells you that he always knew.',[
 ('Wear it','wealth = 40|prestige = 20|'+mod('af_good_credit'))])
Y(205,'theology','evt_peasants','A begging brother has been sleeping in your porch. The kitchen says that he prays all night, out loud, for you, by name. It is keeping the dogs awake. Nobody has asked him to.',[
 ('Ask him what he thinks I have done',ch(30,'add_trait = humble')+'|piety = 25','50'),('Give him a room with a thick door','wealth = -5|piety = 15','40'),('Move him on','piety = -15','10|3 trait = cynical')])
Y(206,'theology','evt_secluded_in_prayer','The child asked you where her grandmother is now. You gave her the proper answer. She thought about it. "But where," she said.',[
 ('Say that I don\'t know',ch(30,'change_learning = 1')+'|'+ch(20,'add_trait = honest'),'50'),('Give the proper answer again, more slowly','piety = 20','30|2 trait = zealous'),('Tell her a story about her grandmother',mod('af_quiet_mind'),'20|2 trait = kind')])
Y(207,'hunting','evt_hunting_scene','You had it in front of you for most of the day. It was an old stag, grey round the mouth, and it knew every trick there is. Now it has stopped, up on the ridge, and is standing quite still against the sky. It is out of breath. So are you.',[
 ('Lower the bow','piety = 15|'+mod('af_quiet_mind'),'50|2 trait = kind'),('Take the shot','prestige = 40|'+ch(20,'change_martial = 1'),'50|2 trait = brave')])
Y(208,'hunting','evt_campfire_hf','The rain has come in, and there is one dry place in the whole wood. A charcoal burner has got there first. He makes room. He has half an onion, and he is already cutting it in two when he sees the badge on your cloak. The knife stops.',[
 ('Take the half','prestige = 10|'+mod('af_knows_names'),'60'),('Share out what is in my saddlebag','wealth = -2|piety = 15|'+ch(20,'add_trait = charitable'),'40')])
Y(209,'war','evt_child_sword','Your old master at arms has started to repeat himself. He has shown the boys the same guard four mornings running. They copy him, and nobody smiles. This morning he corrected yours. He was right.',[
 ('Come back tomorrow, and be corrected again',ch(40,'change_martial = 1')+'|piety = 10','60'),('Give him a chair in the sun, and somebody to shout at','wealth = -5|prestige = 20','40')])
Y(210,'war','evt_council','You have been fighting a battle on the table since supper, with walnuts. It is one that your side lost, a hundred years ago. If the walnuts on the left had waited, just for the length of time it takes to say it, they would have won. You keep saying it.',[
 ('Again, from the beginning',ch(35,'change_martial = 1')+'|'+ch(15,'add_trait = patient'),'70'),('Eat the left wing','prestige = 5|'+tt('It is some comfort.'),'30')])
Y(211,'family','evt_castle_garden','You have found a box of your mother\'s, or perhaps it was her mother\'s. There is a ribbon in it, a tooth, and half of a letter. The half that you have says: "and of course I did not tell him."',[
 ('Ask everybody who is old enough to know',ch(30,'change_intrigue = 1')+'|'+tt('Three of them say that they have no idea. They say it too quickly.'),'50'),('Put it back, and leave it for the next one to find',mod('af_quiet_mind'),'50')])
Y(212,'family','evt_child_play','You have been captured by pirates. They are all under seven. The ransom is a cake, and they have tied you to the good chair, and they are not at all bad at knots. The council is waiting for you downstairs.',[
 ('Send word to the council that I am at sea',mod('af_full_table')+'|random_child = {|\tlimit = { is_alive = yes is_adult = no }|\topinion = { who = ROOT modifier = opinion_happy years = 15 }|}|prestige = -5','60'),('Pay the ransom','wealth = -2|prestige = 10','40')],
 'any_child = { is_alive = yes age = 3 NOT = { age = 9 } }')
Y(213,'scholarship','evt_library','Two books on the same battle. In the one your ancestor held the bridge alone. In the other he was not there. The second was written by a man who was.',[
 ('Write it in the margin of the first',ch(35,'change_learning = 1')+'|prestige = -15|'+ch(20,'add_trait = honest'),'50|2 trait = honest'),('Put the second one on a high shelf','prestige = 25','50|2 trait = proud')])
Y(214,'scholarship','evt_court_physician','You have had an idea about eels. It has kept you up for three nights. You are almost certain that you are right, and to be certain you would only need eleven eels, a large tub, and for nobody to go into the guest chamber until spring.',[
 ('Get the eels','wealth = -5|'+ch(50,'change_learning = 1')+'|prestige = -10|'+tt('A guest goes into the guest chamber.'),'60'),('Write it down, and sleep on it','prestige = 5|'+mod('af_learned'),'40')])
Y(215,'carousing','evt_outside_tavern_hf','It is very late, and you have made a new friend. You have told him everything. He has told you everything. In the morning you will have a clear memory of his face, and of how sorry he looked, and none at all of what you said.',[
 ('Send someone to find out who he was','wealth = -5|'+ch(35,'change_intrigue = 1'),'50'),('Drink water. Drink a great deal of water',ch(20,'add_trait = temperate')+'|prestige = -5','50')])
Y(216,'carousing','evt_feast','The singer was good, and nobody listened to him. They were talking about pigs. He finished, and bowed to the hall, and started to put the harp back in its bag. He did it very carefully, as if it had been the harp that was hurt.',[
 ('Bang on the table. Make him sing it again','prestige = 20|'+ch(35,'change_diplomacy = 1'),'60'),('Take him some wine, and tell him about the pigs',mod('af_knows_names')+'|wealth = -2','40')])
Y(217,'intrigue','evt_whispers','You pay one man to tell you what the cook hears. It has come to your notice that the cook is paying him too, to tell her what you hear. Neither of them knows that you know. It is working very well.',[
 ('Leave it exactly as it is',ch(35,'change_intrigue = 1'),'60'),('Raise the cook\'s wages, and lose the man','wealth = -5|prestige = 10|'+mod('af_drive',3),'40')])
Y(218,'intrigue','evt_spymaster','There is a loose stone behind the tapestry, and behind the stone somebody has been leaving notes. You have read all of them. They are love letters, and quite bad. One of the two is married, and the other is the one who tastes your food.',[
 ('Put the stone back. Correct the spelling first','piety = 10|'+ch(25,'change_intrigue = 1'),'50'),('Let the taster know that I have a use for good friends',mod('af_drive')+'|'+ch(25,'add_trait = deceitful'),'50|2 trait = deceitful')])
Y(219,'seduction','evt_castle_garden','You had practised it. It was going to sound as if it had just occurred to you. The wind changed, and a door slammed, and you said it to somebody\'s aunt. She has not stopped smiling at you since.',[
 ('Bow, and say it again, as if I had meant her','prestige = 15|'+ch(35,'change_diplomacy = 1'),'60'),('Leave by the kitchen','prestige = -10|'+ch(15,'add_trait = shy'),'40')])
Y(220,'seduction','evt_feast','There is a way of asking somebody to dance so that they can say no and still be glad they were asked. You had always thought that your uncle was simply lucky. Tonight you watched his hands.',[
 ('Try it',ch(30,'change_diplomacy = 1')+'|'+mod('af_drive',3),'60'),('Ask him how many said no',tt('Nearly all of them, he says, and laughs until he has to sit down.')+'|prestige = 5','40')])

# ---- Ambicoes
AMB=[
# nome, icone, titulo, desc, tt, potential, success, abort extra, chance, premio(a,b), texto, pic, nivel
('squire','obj_become_a_knight','Make a Knight','wants to take a child who can hardly lift a sword, and give the realm back a knight.','A squire of yours has been knighted by your hand',
 'trait = knight|NOT = { has_character_flag = ko_made_knight }','has_character_flag = ko_made_knight','',50,'A','You have taught somebody everything you know. It took years, and it went by like an afternoon. When people talk about the new knight they say your name too, afterwards, as one gives the name of a smith.','GFX_knighted'),
('tourney','obj_become_a_famous_tourney_knight','Win a Tourney','wants to hear a crowd stand up.','Win a joust, in a tourney of any size',
 'combat_rating = 20|NOT = { has_character_modifier = small_tourny_1st }|NOT = { has_character_modifier = normal_tourny_1st }|NOT = { has_character_modifier = grand_tourny_1st }|NOT = { age = 50 }','OR = { has_character_modifier = small_tourny_1st has_character_modifier = normal_tourny_1st has_character_modifier = grand_tourny_1st }','',60,'A','They stood up. For about as long as it takes to ride the length of a field, every person you could see was on their feet and making a noise, and it was for you. Your ears are still ringing. You have a bruise the shape of a dinner plate.','GFX_evt_joust'),
('order','obj_get_lifestyle','Rise in the Society','wants a place near the head of the table.','Reach the third rank in your society',
 'is_in_society = yes|NOT = { society_rank == 3 }|NOT = { society_rank == 4 }','OR = { society_rank == 3 society_rank == 4 }','is_in_society = no',60,'B','They have stopped explaining things to you. You noticed it tonight. Somebody made one of the old jokes, and you had laughed before you remembered that you never used to understand it.','GFX_evt_council'),
('house','obj_five_children','Fill the Empty Rooms','walks past too many closed doors, and wants the house to be loud again.','Your dynasty has at least seven living members',
 'NOT = { dynasty = 0 }|NOT = { any_dynasty_member = { count = 4 is_alive = yes } }','any_dynasty_member = { count = 7 is_alive = yes }','',80,'B','There is a queue for the bath. Somebody has drawn a horse on the wall of the long gallery, at about knee height. The shutters in the east wing are open, for the first time since you were small, and you have twice been asked to be quiet by a nurse.','GFX_evt_child_play'),
('avenge','plot_kill_character','Settle an Old Account','knows who did it, and sleeps badly.','Whoever is known to have murdered your parent, child, sibling or spouse is dead, or is in your dungeon',
 'ae_unpaid_kin_trigger = yes','NOT = { ae_unpaid_kin_trigger = yes }','',200,'B','It is done. You had thought that there would be more of it, somehow. You went and told them, at the place where they are buried. Then you stayed there a while, because there was nothing that you had to do next.','GFX_evt_gravedigger_hf'),
('debt','obj_amass_wealth','Owe Nobody','is tired of being so polite to bankers.','Have no loan of any kind',
 'OR = { has_character_modifier = loan_timer has_character_flag = loan_taken }','NOT = { has_character_modifier = loan_timer } NOT = { has_character_flag = loan_taken }','',150,'A','The banker counted it, and wrote a word in his book, and shut the book. He was extremely courteous. You walked back through the town and it took you some time to realise that you were walking differently.','GFX_evt_market'),
('winter','obj_see_realm_prosper_5','Be Ready for Winter','has begun to count the sacks.','Your capital has a winter reserve, or a store of grain',
 'NOT = { has_global_flag = asoiaf_harsh_winter }|capital_scope = { NOT = { has_province_modifier = small_winter_reserve } NOT = { has_province_modifier = large_winter_reserve } }','capital_scope = { OR = { has_province_modifier = small_winter_reserve has_province_modifier = large_winter_reserve } }','',50,'A','The cellars are full. People laugh about it a little, since the sun is out, and somebody has made up a song about the turnips. You let them. You went up to the wall this evening and looked north for a while.','GFX_winter_3'),
('command','obj_improve_martial','Learn to Command','is tired of standing at the back with the maps.','Have at least one commander trait',
 'martial = 6|ae_commander_trait_trigger = no','ae_commander_trait_trigger = yes','trait = craven',60,'A','You said "now", in an ordinary voice, and four hundred people did it. You had not really believed that they would. You are careful, these days, about what you say in an ordinary voice.','GFX_evt_manage_troops'),
('peace','obj_make_friend','Bury the Old Hatred','is too old for this, or feels it.','Have no living rival',
 'any_rival = { is_alive = yes }','NOT = { any_rival = { is_alive = yes } }','',30,'A','You reached for it this morning, out of habit, as one puts a tongue to a bad tooth, and it was not there. You have the whole day in front of you. It is slightly alarming.','GFX_evt_council_agreement'),
('match','obj_marry_ruler','Marry into a Great House','has a child to marry, and has been looking at the bigger castles.','A child of yours is married to a great lord, or to the child of one',
 'NOT = { higher_tier_than = DUKE }|any_child = { is_alive = yes is_married = no }|NOT = { ae_great_match_trigger = yes }','ae_great_match_trigger = yes','NOT = { any_child = { is_alive = yes } }',80,'B','There were so many of them, and their cloaks were so good. Your own people had been scrubbed until they shone. You watched your child walk up the middle of all that without looking to either side, and you thought: who taught you that? It took you until the second course to work it out.','GFX_evt_feast'),
('guests','obj_become_exalted','Fill the Hall','has a great many chairs, and nobody sitting in them.','Hold a great feast, a summer fair or a tourney',
 'wealth = 50|NOT = { ae_hosting_trigger = yes }','ae_hosting_trigger = yes','',50,'A','Somebody was sick in the fountain. There is a man asleep in the kennels whom nobody can identify. A lady you hardly know held on to both of your hands when she left, and said that she had forgotten what it was like.','GFX_evt_feast'),
('voice','obj_become_king','Be Heard at the Council','has given a word to someone, and means to see them chosen.','The Great Council chooses the one you spoke for',
 'has_global_flag = council_dawn|NOT = { has_global_flag = cd_closed }|ae_voted_trigger = yes','ae_vote_won_trigger = yes','AND = { has_global_flag = cd_closed NOT = { ae_vote_won_trigger = yes } }',200,'C','They have all gone home. There is straw on the floor of that enormous ruined hall, and a glove, and the place where you stood. You said one name, once, out loud. Your knees were shaking. You do not suppose that anyone will ever know that, and you are not going to tell them.','GFX_evt_council'),
]
o=[]
for n,ic,ti,de,tx,pot,suc,ab,fac,pr,txt,pic in AMB:
    i=300+len(o)
    who='NOT = { age = 40 }' if n=='tourney' else ''
    o.append('''obj_ae_%s = {
	type = character
	potential = {
		is_playable = yes
		is_landed = yes
		is_adult = yes
		is_incapable = no
		prisoner = no
		NOT_mythical_creature_trigger = yes
		NOT = { has_character_flag = obj_ae_%s_done }
%s	}
	allow = {
		is_adult = yes
		prisoner = no
	}
	chance = {
		factor = %d
		modifier = { factor = 0.5 trait = content }
		modifier = { factor = 1.5 trait = ambitious }
		modifier = { factor = 0 NOT = { had_global_flag = { flag = ae_after_start days = 60 } } }
%s	}
	success = {
		custom_tooltip = {
			text = obj_ae_%s_tt
			hidden_tooltip = { %s }
		}
	}
	effect = {
		set_character_flag = obj_ae_%s_done
		custom_tooltip = { text = ae_ambition_reward_tt }
		hidden_tooltip = { character_event = { id = af.%d } }
	}
	abort = {
		OR = {
			is_incapable = yes
			is_playable = no
			is_landed = no
%s		}
	}
	abort_effect = { }
}
'''%(n,n,''.join('\t\t%s\n'%x for x in pot.split('|')),fac,{'squire':'\t\tmodifier = { factor = 0 NOT = { any_ward = { trait = squire } } }\n','tourney':'\t\tmodifier = { factor = 0 trait = craven }\n\t\tmodifier = { factor = 2 trait = brave }\n','peace':'\t\tmodifier = { factor = 3 trait = kind }\n\t\tmodifier = { factor = 0 trait = wroth }\n','avenge':'\t\tmodifier = { factor = 2 trait = wroth }\n\t\tmodifier = { factor = 0.3 trait = kind }\n','guests':'\t\tmodifier = { factor = 2 trait = gregarious }\n\t\tmodifier = { factor = 0 trait = shy }\n\t\tmodifier = { factor = 0 NOT = { wealth = 150 } }\n','winter':'\t\tmodifier = { factor = 2 trait = patient }\n\t\tmodifier = { factor = 2 culture_group = first_men }\n','command':'\t\tmodifier = { factor = 0 trait = craven }\n\t\tmodifier = { factor = 2 has_focus = focus_war }\n','house':'\t\tmodifier = { factor = 0 age = 55 }\n'}.get(n,''),n,suc,n,i,'\t\t\t%s\n'%ab if ab else ''))
    pr1={'A':('prestige = 75|'+mod('af_fame'),'prestige = 75|'+mod('af_drive')),'B':('prestige = 150|'+mod('af_fame',10),'prestige = 150|'+mod('af_full_table',10)),'C':('prestige = 300|'+mod('af_fame',15),'prestige = 300|'+mod('af_fair_hearing',15))}[pr]
    E(i,pic[4:],txt,[('Let people talk about it',pr1[0],'50|2 trait = proud'),('Keep it to myself, and get on',pr1[1],'50|2 trait = humble')])
LOC=''
for n,ic,ti,de,tx,*_ in AMB:
    LOC+='@loc obj_ae_%s;%s\n@loc obj_ae_%s_title;%s\n@loc obj_ae_%s_desc;[This.GetTitledFirstName] %s\n@loc obj_ae_%s_tt;%s\n'%(n,ti,n,ti,n,de,n,tx)
LOC+='''@loc ae_ambition_reward_tt;You choose what comes of it: a name, or something quieter.
'''
MOD=dict(af_fair_hearing=('vassal_opinion = 3|town_opinion = 5','A Fair Hearing','People go home from here having been listened to, which is not the same as having won, but it is close.'),
 af_good_credit=('stewardship = 1|global_tax_modifier = 0.03','Good Credit','This character pays, and on the day.'),
 af_quiet_mind=('learning = 1|health = 0.25','A Quiet Mind','Something has been put down. It was heavier than it looked.'),
 af_drive=('intrigue = 1|martial = 1','Up Before the Servants','This character knows what they want, and has started on it already.'),
 af_drilled=('land_morale = 0.05|land_organisation = 0.05','Drilled','They turn left when they are told to, and nearly all of them know which it is.'),
 af_knows_names=('levy_size = 0.05|diplomacy = 1','Knows Their Names','It is a small thing to call a man by his name. They walk further for it.'),
 af_full_table=('diplomacy = 1|dynasty_opinion = 5','A Full Table','There are too many of them, and they are too loud, and nobody has gone home.'),
 af_learned=('learning = 1|monthly_character_prestige = 0.1','Letters from Oldtown','This character has asked a sensible question, and had a sensible answer.'),
 af_fame=('monthly_character_prestige = 0.3|general_opinion = 3','Spoken Of','Two villages away they have the story slightly wrong, but the name is right.'))
MT='# Focos e ambicoes (AGOT Enhancement)\n'
for k,(v,n,d) in MOD.items():
    MT+='%s = {\n%s\ticon = 1\n}\n'%(k,''.join('\t%s\n'%x for x in v.split('|')));LOC+='@loc %s;%s\n@loc %s_desc;%s\n'%(k,n,k,d)
MT+='af_rewarded = {\n\ticon = 1\n}\n';LOC+='@loc af_rewarded;Rested on It\n@loc af_rewarded_desc;An ambition was met not long ago.\n'
DEC=[('hear','rulership','ask_help_to_manage_titles','is_landed = yes',100,'Hear Petitions','Open the doors, and listen to whoever is there. It takes a whole day and some of them bring animals.','Someone will come before you with a case.'),
('ship','business','conscript_merchant_ships','wealth = 40',110,'Send a Ship East','Put your own money in a hold, and wait. You can choose a dull cargo or an interesting one.','You will choose a cargo. You need at least 40 gold.'),
('vigil','theology','do_penance','',120,'Keep a Vigil','One night, awake, in a holy place, with nobody to talk to.','You will spend a night awake.'),
('muster','war','warrior_lodge_summon_commander','is_landed = yes|war = no',130,'Call a Muster','Have them all out on a field, for three days, and find out what they can do.','Your people will turn out, and you will decide what to do with them.'),
('supper','family','feast','wealth = 15|any_dynasty_member = { NOT = { character = ROOT } is_close_relative = ROOT is_alive = yes }',140,'One Table','Have the whole family to supper. They will all come. That is the risk of it.','You will need to think about who sits by whom.'),
('citadel','scholarship','write_theory_paper','wealth = 10|NOT = { trait = blinded }',150,'Write to the Citadel','The archmaesters will answer one question, if it is a good one, and if the raven finds them awake.','You may ask one question. The answer takes about three months.')]
DT='# Uma acao para cada foco do AGOT que nao tinha nenhuma (AGOT Enhancement)\ndecisions = {\n'
G='spriteTypes = {\n'
def spr(n,f): return '\tspriteType = {\n\t\tname = "%s"\n\t\ttexturefile = "%s"\n\t\tnoOfFrames = 1\n\t\tnorefcount = yes\n\t\teffectFile = "gfx/FX/buttonstate.lua"\n\t}\n'%(n,f)
for n,foc,ic,al,i,ti,de,te in DEC:
    DT+='''	af_%s = {
		only_playable = yes
		is_high_prio = yes
		ai_check_interval = 36
		potential = {
			has_focus = focus_%s
			is_adult = yes
		}
		allow = {
			prisoner = no
			is_incapable = no
			in_command = no
			NOT = { is_inaccessible_trigger = yes }
%s			custom_tooltip = {
				text = af_wait_tt
				hidden_trigger = {
					OR = {
						NOT = { has_character_flag = af_did_%s }
						had_character_flag = { flag = af_did_%s days = 730 }
					}
				}
			}
		}
		effect = {
			hidden_tooltip = {
				clr_character_flag = af_did_%s
				set_character_flag = af_did_%s
				character_event = { id = af.%d }
			}
			custom_tooltip = { text = af_%s_tt }
		}
		ai_will_do = {
			factor = 0.3
			modifier = { factor = 0 NOT = { wealth = 100 } }
			modifier = { factor = 0 has_character_modifier = loan_timer }
			modifier = { factor = 0 NOT = { had_global_flag = { flag = ae_after_start days = 60 } } }
		}
	}
'''%(n,foc,''.join('\t\t\t%s\n'%x for x in al.split('|') if x),n,n,n,n,i,n)
    LOC+='@loc af_%s;%s\n@loc af_%s_desc;%s\n@loc af_%s_tt;%s\n'%(n,ti,n,de,n,te)
    G+=spr('GFX_af_'+n,'gfx\\\\interface\\\\decision_icon_af_%s.dds'%n).replace('\t\tnoOfFrames = 1\n\t\tnorefcount = yes\n\t\teffectFile = "gfx/FX/buttonstate.lua"\n','')
DT+='}\n';LOC+='@loc af_wait_tt;Has not done this in the last two years\n'
for a in AMB: G+=spr('GFX_obj_ae_'+a[0],'gfx/ambitions/obj_ae_%s.dds'%a[0])
G+='}\n'
# premio unico para ambicoes antigas
E(1,'evt_council_agreement','You wanted it for a long time, and now you have it. You keep looking at it sideways. The morning after was just a morning. But something has moved over to make room, and it is up to you what to put there.',[
 ('Let people talk about it',mod('af_fame'),'40|2 trait = proud'),
 ('See to those who helped me',mod('af_fair_hearing'),'30|2 trait = kind'),
 ('What next?',mod('af_drive'),'30|2 trait = ambitious')],trig='NOT = { has_character_modifier = af_rewarded }',imm='add_character_modifier = { name = af_rewarded years = 5 hidden = yes }')
T='''@file common/scripted_triggers/28_ae_focos.txt
# Focos e ambicoes (AGOT Enhancement)
# So conta assassinato descoberto; morte secreta nao aparece
ae_unpaid_kin_trigger = {
	OR = {
		father_even_if_dead = { is_alive = no death_murder_known_trigger = yes killer = { is_alive = yes NOT = { character = ROOT } NOT = { AND = { prisoner = yes host = { character = ROOT } } } } }
		mother_even_if_dead = { is_alive = no death_murder_known_trigger = yes killer = { is_alive = yes NOT = { character = ROOT } NOT = { AND = { prisoner = yes host = { character = ROOT } } } } }
		any_child_even_if_dead = { is_alive = no death_murder_known_trigger = yes killer = { is_alive = yes NOT = { character = ROOT } NOT = { AND = { prisoner = yes host = { character = ROOT } } } } }
		any_sibling_even_if_dead = { is_alive = no death_murder_known_trigger = yes killer = { is_alive = yes NOT = { character = ROOT } NOT = { AND = { prisoner = yes host = { character = ROOT } } } } }
		any_spouse_even_if_dead = { is_alive = no death_murder_known_trigger = yes killer = { is_alive = yes NOT = { character = ROOT } NOT = { AND = { prisoner = yes host = { character = ROOT } } } } }
	}
}
ae_great_match_trigger = {
	any_child = {
		is_alive = yes
		any_spouse = {
			NOT = { dynasty = ROOT }
			OR = {
				higher_tier_than = DUKE
				father = { higher_tier_than = DUKE }
				mother = { higher_tier_than = DUKE }
			}
		}
	}
}
# leadership_traits so vale na definicao do traco: como condicao o jogo joga fora e a ambicao trava
# a lista sao os tracos com leader = yes
ae_commander_trait_trigger = {
	OR = {
		trait = light_foot_leader
		trait = heavy_infantry_leader
		trait = cavalry_leader
		trait = war_elephant_leader
		trait = inspiring_leader
		trait = trickster
		trait = organizer
		trait = defensive_leader
		trait = experimenter
		trait = flanker
		trait = narrow_flank_leader
		trait = aggressive_leader
		trait = unyielding_leader
		trait = siege_leader
		trait = holy_warrior
		trait = back_seat_leader
		trait = flat_terrain_leader
		trait = rough_terrain_leader
		trait = mountain_terrain_leader
		trait = desert_terrain_leader
		trait = jungle_terrain_leader
		trait = norse_leader
		trait = tengri_leader
		trait = baltic_leader
		trait = finnish_leader
		trait = slavic_leader
		trait = west_african_leader
		trait = zun_leader
		trait = bon_leader
		trait = hellenic_leader
		trait = master_of_flame
		trait = logistics_expert
		trait = levy_coordinator
		trait = sapper
	}
}
ae_hosting_trigger = {
	OR = {
		has_character_modifier = holding_large_feast
		has_character_modifier = holding_summer_fair
		has_character_modifier = holding_epic_tournament
	}
}
ae_voted_trigger = {
	OR = {
		has_character_flag = cd_for_aegon
		has_character_flag = cd_for_crown
		has_character_flag = cd_for_dany
		has_character_flag = cd_for_jon
		has_character_flag = cd_for_lord
	}
}
ae_vote_won_trigger = {
	OR = {
		AND = { has_character_flag = cd_for_aegon has_global_flag = cd_won_aegon }
		AND = { has_character_flag = cd_for_crown has_global_flag = cd_won_crown }
		AND = { has_character_flag = cd_for_dany has_global_flag = cd_won_dany }
		AND = { has_character_flag = cd_for_jon has_global_flag = cd_won_jon }
		AND = { has_character_flag = cd_for_lord has_global_flag = cd_won_lord }
	}
}

@file common/objectives/zz_ae_ambitions.txt
# Ambicoes novas (AGOT Enhancement). Cada uma so uma vez por pessoa. Premio em af.300 a af.311
'''+'\n'.join(o)+'''
@file common/event_modifiers/28_ae_focos.txt
'''+MT+'''
@file decisions/ae_focus_decisions.txt
'''+DT+'''
@file events/ae_focus_events.txt
# Focos e ambicoes (AGOT Enhancement): gerado de ferramentas/fontes/focos.txt
# .1 premio das ambicoes antigas; .100 a .153 as seis acoes; .201 a .220 e .230 sorteio dos focos; .300 a .311 ambicoes novas
namespace = af

'''+''.join(ev)+'''
@file interface/AE_focos.gfx
'''+G+'\n'+LOC
open('ferramentas/fontes/focos.txt','w',encoding='utf8',newline='\n').write(T)
print(len(ev),P)
