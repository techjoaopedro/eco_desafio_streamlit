import streamlit as st
import random

# Configuração da página
st.set_page_config(page_title="EcoDesafio 2.0", page_icon="🌱", layout="centered")

# Estilo CSS customizado para o visual moderno
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3em;
        font-weight: bold;
    }
    .explanation-box {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #10b981;
        margin-bottom: 20px;
        color: #f8fafc;
    }
    </style>
    """, unsafe_allow_html=True)

# Banco de dados com 70 questões simplificadas (Português Brasil)
ALL_QUESTIONS = [
    {"question": "O planeta está esquentando rápido demais. Quem é o maior 'culpado' por isso?", "options": ["Vulcões espalhados pelo mundo", "Gases que soltamos ao queimar combustíveis e derrubar árvores", "O sol que resolveu brilhar mais forte", "A mudança natural da órbita da Terra"], "correct": "Gases que soltamos ao queimar combustíveis e derrubar árvores", "explanation": "Carros e fábricas jogam gases no ar que criam uma 'capa', prendendo o calor aqui dentro."},
    {"question": "O que significa dizer que um lugar tem muita 'Biodiversidade'?", "options": ["Que tem muita água limpa lá", "Que existem muitas pedras e minerais diferentes", "Que existe uma variedade enorme de diferentes seres vivos no local", "Que o lugar é bom para plantar apenas um tipo de semente"], "correct": "Que existe uma variedade enorme de diferentes seres vivos no local", "explanation": "Biodiversidade é o time completo da vida: plantas, bichos e fungos vivendo juntos."},
    {"question": "Você esqueceu uma garrafa de plástico na praia. Quanto tempo ela pode poluir o mar?", "options": ["Uns 10 anos", "Cerca de 50 anos", "Mais de 400 anos", "Ela vira areia em 2 meses"], "correct": "Mais de 400 anos", "explanation": "O plástico é quase 'imortal'. Ele vira pedacinhos minúsculos, mas demora séculos para sumir."},
    {"question": "Energia solar e eólica são 'renováveis'. Por que elas têm esse nome?", "options": ["Porque nunca acabam e se renovam sozinhas", "Porque usamos para carregar o celular", "Porque o governo muda as regras todo ano", "Porque poluem igual ao petróleo"], "correct": "Porque nunca acabam e se renovam sozinhas", "explanation": "O sol e o vento estão sempre aí. O petróleo, se acabar, não tem como fabricar mais rápido."},
    {"question": "Para que servem aquelas árvores que ficam na beira dos rios (Mata Ciliar)?", "options": ["Só para enfeitar o rio", "Para os peixes fugirem do sol", "Para segurar a terra e não deixar o rio entupir de lama", "Para impedir as pessoas de nadarem"], "correct": "Para segurar a terra e não deixar o rio entupir de lama", "explanation": "Sem essas árvores, a chuva leva a terra pro fundo do rio e ele acaba 'secando' por ficar raso."},
    {"question": "O que é ser um 'consumidor consciente'?", "options": ["Comprar só o que está na promoção", "Pensar se você realmente precisa do produto e de onde ele veio", "Comprar tudo o que vê na internet", "Parar de comprar qualquer coisa"], "correct": "Pensar se você realmente precisa do produto e de onde ele veio", "explanation": "É escolher marcas que não estragam a natureza e não escravizam pessoas."},
    {"question": "Onde está a maior parte da água que podemos usar no planeta?", "options": ["Nos rios e lagos visíveis", "Geleiras e debaixo da terra (nos aquíferos)", "Nas nuvens esperando a chuva", "Nas garrafas de água do mercado"], "correct": "Geleiras e debaixo da terra (nos aquíferos)", "explanation": "A água dos rios é só um pouquinho. A maior parte está escondida sob o solo ou congelada."},
    {"question": "Reciclar latinha de alumínio é bom porque:", "options": ["É um passatempo legal", "Gasta muito menos energia e evita cavar mais buracos na terra", "Elas ficam mais brilhantes", "Não muda nada no meio ambiente"], "correct": "Gasta muito menos energia e evita cavar mais buracos na terra", "explanation": "Fazer uma latinha do zero gasta 20 vezes mais energia do que reciclar uma usada."},
    {"question": "O que as plantas 'comem' do ar para crescer e nos ajudar?", "options": ["Elas respiram oxigênio", "Elas 'sugam' o gás poluente (CO2) e soltam oxigênio", "Elas comem insetos que voam", "Elas vivem só de luz"], "correct": "Elas 'sugam' o gás poluente (CO2) e soltam oxigênio", "explanation": "As plantas limpam o ar para nós enquanto fabricam o próprio alimento."},
    {"question": "O tal do 'Desenvolvimento Sustentável' é:", "options": ["Parar de construir coisas", "Ganhar dinheiro sem pensar no futuro", "Crescer usando recursos sem estragar o mundo para quem vem depois", "Mudar todo mundo para a floresta"], "correct": "Crescer usando recursos sem estragar o mundo para quem vem depois", "explanation": "É viver bem hoje sem deixar o planeta destruído para os seus filhos."},
    {"question": "A camada de ozônio protege a gente de quê?", "options": ["De meteoritos", "Dos raios do sol que causam doenças na pele", "Do oxigênio que quer fugir pro espaço", "Do frio do universo"], "correct": "Dos raios do sol que causam doenças na pele", "explanation": "Ela funciona como um filtro solar gigante que protege todos os seres vivos."},
    {"question": "O que acontece se usarmos os recursos da Terra rápido demais?", "options": ["A Terra fabrica mais no dia seguinte", "Os recursos acabam (esgotamento)", "Eles ficam mais baratos", "Nada, a natureza é infinita"], "correct": "Os recursos acabam (esgotamento)", "explanation": "A natureza tem um tempo para se recuperar. Se a gente corre demais, o estoque acaba."},
    {"question": "A Floresta Amazônica é importante por quê?", "options": ["Porque tem muita areia", "Porque ela regula o clima e guarda milhares de espécies de vida", "Porque é o único lugar com árvores no mundo", "Porque é um bom lugar para construir shoppings"], "correct": "Porque ela regula o clima e guarda milhares de espécies de vida", "explanation": "Ela 'fabrica' chuva para o Brasil inteiro e abriga bichos que não existem em nenhum outro lugar."},
    {"question": "Qual o problema de criar grandes represas para energia (Hidrelétricas)?", "options": ["A água fica cansada", "Inunda florestas e cidades, tirando animais e pessoas de casa", "Faz o rio correr para trás", "Não tem nenhum problema"], "correct": "Inunda florestas e cidades, tirando animais e pessoas de casa", "explanation": "Embora a energia seja limpa, o alagamento destrói o habitat de muita vida selvagem."},
    {"question": "O que é uma 'Espécie Invasora'?", "options": ["Um bicho de outro planeta", "Um animal que entra na casa das pessoas", "Um ser vivo levado para onde não devia e que bagunça a natureza local", "Animais que gostam de brigar"], "correct": "Um ser vivo levado para onde não devia e que bagunça a natureza local", "explanation": "Como não tem 'inimigos' no lugar novo, eles se espalham e acabam com os bichos nativos."},
    {"question": "A compostagem transforma restos de comida em:", "options": ["Plástico", "Combustível de carro", "Adubo natural para as plantas", "Ração para cachorro"], "correct": "Adubo natural para as plantas", "explanation": "Em vez de virar lixo fedorento, a casca da fruta vira 'vitamina' para a terra."},
    {"question": "O que a 'Pegada Ecológica' calcula?", "options": ["O tamanho do sapato", "Quanto de natureza você precisa para manter o seu estilo de vida", "Quantos passos você dá", "O tamanho das florestas"], "correct": "Quanto de natureza você precisa para manter o seu estilo de vida", "explanation": "Ela diz se o seu jeito de viver 'cabe' em um planeta só ou se precisaríamos de vários."},
    {"question": "O efeito estufa é natural?", "options": ["Sim, ele mantém a Terra quentinha para a gente viver", "Não, é um erro do céu", "Sim, mas ele só serve para as plantas", "Não, ele foi criado pelas fábricas"], "correct": "Sim, ele mantém a Terra quentinha para a gente viver", "explanation": "Ele é bom! O problema é que a poluição deixou ele 'forte' demais, esquentando muito."},
    {"question": "Entre Reduzir, Reutilizar e Reciclar, qual vem primeiro?", "options": ["Reciclar, porque é mais fácil", "Reduzir, porque o melhor é não criar lixo", "Reutilizar, para economizar", "Tanto faz a ordem"], "correct": "Reduzir, porque o melhor é não criar lixo", "explanation": "Se você não compra o que não precisa, nem gera lixo para reciclar depois."},
    {"question": "O que causa a tal da 'Chuva Ácida'?", "options": ["Sal do mar", "Fumaça de fábricas e carros que se mistura com as nuvens", "Lixo jogado no chão", "Luz solar forte"], "correct": "Fumaça de fábricas e carros que se mistura com as nuvens", "explanation": "A poluição sobe, vira ácido no céu e cai estragando plantas e prédios."},
    {"question": "Placas solares no telhado servem para quê?", "options": ["Para esquentar a casa", "Para transformar luz do sol em eletricidade", "Para segurar as telhas", "Só para enfeitar"], "correct": "Para transformar luz do sol em eletricidade", "explanation": "É um jeito de ter energia sem precisar queimar nada ou inundar rios."},
    {"question": "Como a terra vira um deserto (Desertificação)?", "options": ["Se parar de chover por 2 dias", "Por causa do desmatamento e uso de venenos no solo", "Porque os cactos nascem", "É um processo natural de todo lugar"], "correct": "Por causa do desmatamento e uso de venenos no solo", "explanation": "Tirar a mata deixa a terra desprotegida e 'morta', sem conseguir segurar água."},
    {"question": "Parques Nacionais e Reservas são criados para:", "options": ["Vender madeira", "Proteger a natureza e os animais por lei", "Construir hotéis", "As pessoas morarem"], "correct": "Proteger a natureza e os animais por lei", "explanation": "São lugares onde a natureza é a prioridade e ninguém pode destruir."},
    {"question": "Onde jogar um celular ou pilha que não funciona mais?", "options": ["No lixo de casa", "No quintal", "Em postos de coleta de lixo eletrônico", "No lixo reciclável comum"], "correct": "Em postos de coleta de lixo eletrônico", "explanation": "Eles têm venenos dentro que podem vazar e contaminar a água que bebemos."},
    {"question": "O que é ter 'Saneamento Básico' na cidade?", "options": ["Limpar a rua", "Ter água tratada e esgoto que não vai direto pro rio", "Ter hospitais", "Ter escolas"], "correct": "Ter água tratada e esgoto que não vai direto pro rio", "explanation": "É o sistema que cuida da limpeza da água e dos dejetos para ninguém ficar doente."},
    {"question": "Microplásticos são perigosos porque:", "options": ["Eles furam o pé", "São minúsculos, os peixes comem e isso chega na nossa comida", "Eles estouram", "Eles mudam a cor do mar"], "correct": "São minúsculos, os peixes comem e isso chega na nossa comida", "explanation": "Como são quase invisíveis, entram no corpo dos animais e causam doenças."},
    {"question": "Qual a vantagem da energia que vem do vento (Eólica)?", "options": ["Ela refresca o ar", "Não polui e o vento nunca acaba", "É fácil de levar na mochila", "Faz as nuvens andarem"], "correct": "Não polui e o vento nunca acaba", "explanation": "É uma das energias mais limpas do mundo porque usa só a força da natureza."},
    {"question": "Quando derrubam a floresta, o que acontece com os bichos?", "options": ["Eles vão morar em hotéis", "Eles perdem a casa e a comida, podendo até sumir para sempre", "Eles aprendem a viver na cidade", "Eles ficam felizes"], "correct": "Eles perdem a casa e a comida, podendo até sumir para sempre", "explanation": "Sem a floresta, o animal não tem onde se esconder nem o que comer."},
    {"question": "Agroecologia é plantar de um jeito que:", "options": ["Usa muitos robôs", "Não usa venenos e respeita o tempo da terra", "Usa muita química", "Só planta uma coisa só"], "correct": "Não usa venenos e respeita o tempo da terra", "explanation": "É produzir comida saudável cuidando da saúde da terra ao mesmo tempo."},
    {"question": "Acordos entre países sobre o clima servem para:", "options": ["Trocar mercadorias", "Fazer todo mundo poluir menos para o planeta não esquentar", "Decidir feriados", "Dividir dinheiro"], "correct": "Fazer todo mundo poluir menos para o planeta não esquentar", "explanation": "É o mundo inteiro tentando se salvar de desastres naturais."},
    {"question": "O que mais polui os oceanos hoje?", "options": ["Vidro", "Madeira", "Lixo de plástico (sacolas, canudos, redes)", "Papel"], "correct": "Lixo de plástico (sacolas, canudos, redes)", "explanation": "Tartarugas e baleias morrem ao comer plástico achando que é comida."},
    {"question": "Energia de 'biomassa' usa o quê?", "options": ["Pedras", "Restos de plantas, cascas e madeira", "Baterias", "Luz de lanterna"], "correct": "Restos de plantas, cascas e madeira", "explanation": "Usa o que seria 'lixo' vegetal para queimar e fazer eletricidade."},
    {"question": "Por que precisamos tanto das abelhas?", "options": ["Só por causa do mel", "Elas ajudam as plantas a terem frutos e sementes", "Elas são bonitas", "Elas não são importantes"], "correct": "Elas ajudam as plantas a terem frutos e sementes", "explanation": "Sem as abelhas, a maioria das frutas e legumes que comemos deixaria de existir."},
    {"question": "O que é 'Greenwashing' (Migué Ecológico)?", "options": ["Lavar o carro", "Empresas que fingem que cuidam da natureza só para vender", "Pintar tudo de verde", "Vender plantas"], "correct": "Empresas que fingem que cuidam da natureza só para vender", "explanation": "É quando a propaganda mente dizendo que um produto é 'bio' ou 'eco'."},
    {"question": "Corredores Ecológicos servem para:", "options": ["Pessoas correrem", "Ligar matas para os animais passarem em segurança", "Fazer estradas", "Plantar árvores em linha"], "correct": "Ligar matas para os animais passarem em segurança", "explanation": "Eles funcionam como pontes para os bichos não ficarem presos em lugares pequenos."},
    {"question": "Mudar o tipo de planta na fazenda (Rotação) serve para:", "options": ["Mudar o visual", "Deixar a terra sempre rica e sem pragas", "Colher mais rápido", "Usar máquinas novas"], "correct": "Deixar a terra sempre rica e sem pragas", "explanation": "Plantar a mesma coisa sempre 'cansa' a terra. Mudar ajuda ela a descansar."},
    {"question": "Na 'Economia Circular', o que acontece com o lixo?", "options": ["Ele é enterrado", "Nada vira lixo: tudo é consertado ou vira algo novo", "Ele é jogado no mar", "Ele é mandado pro espaço"], "correct": "Nada vira lixo: tudo é consertado ou vira algo novo", "explanation": "Copia a natureza, onde o resto de um bicho vira comida de outro."},
    {"question": "Para que serve a 'Água de Reuso'?", "options": ["Para beber", "Para lavar calçada, regar plantas ou dar descarga", "Para tomar banho", "Para cozinhar"], "correct": "Para lavar calçada, regar plantas ou dar descarga", "explanation": "Não precisamos gastar água potável (de beber) para limpar o chão."},
    {"question": "O que acontece quando o lago fica verde, fedido e os peixes morrem?", "options": ["Os peixes ficaram com sono", "Jogaram muito esgoto e as algas 'roubaram' o ar da água", "A água ficou com frio", "Nasceram muitas flores"], "correct": "Jogaram muito esgoto e as algas 'roubaram' o ar da água", "explanation": "O esgoto faz as algas crescerem demais, acabando com o oxigênio dos peixes."},
    {"question": "Os Manguezais são 'berçários' porque:", "options": ["São bons para dormir", "Muitos peixes e caranguejos nascem lá em segurança", "Têm lama quentinha", "As aves fazem ninhos lá"], "correct": "Muitos peixes e caranguejos nascem lá em segurança", "explanation": "As raízes protegem os filhotes de predadores grandes."},
    {"question": "Justiça Ambiental defende que:", "options": ["Só os ricos tenham parques", "Ninguém sofra com poluição por ser pobre", "A natureza tenha um juiz", "Todos usem uniforme verde"], "correct": "Ninguém sofra com poluição por ser pobre", "explanation": "Lixões e fábricas sujas não podem ficar sempre perto de quem tem menos dinheiro."},
    {"question": "O que a natureza nos dá 'de graça' (Serviços)?", "options": ["Internet", "Ar puro, água limpa e comida", "Brinquedos", "Roupas de marca"], "correct": "Ar puro, água limpa e comida", "explanation": "Se a gente destruir a natureza, vai ter que pagar caro para tentar fabricar essas coisas."},
    {"question": "Corais ficando brancos no mar é sinal de:", "options": ["Que eles estão limpos", "Que a água esquentou demais e eles estão morrendo", "Que eles são novos", "Que eles mudaram de cor"], "correct": "Que a água esquentou demais e eles estão morrendo", "explanation": "O calor mata os corais, que são a casa de milhares de peixes."},
    {"question": "Andar de ônibus ajuda o planeta por quê?", "options": ["É mais barato", "Leva muita gente junta, soltando menos fumaça que muitos carros", "É mais rápido", "Não usa combustível"], "correct": "Leva muita gente junta, soltando menos fumaça que muitos carros", "explanation": "Menos motores ligados nas ruas significa um ar mais gostoso de respirar."},
    {"question": "O que é quando fazem coisas que queparam rápido de propósito?", "options": ["Produtos de qualidade", "Truque para você comprar coisas novas o tempo todo", "Azar do comprador", "Nova tecnologia"], "correct": "Truque para você comprar coisas novas o tempo todo", "explanation": "Isso cria montanhas de lixo e gasta os recursos da Terra à toa."},
    {"question": "A 'Crise do Clima' é perigosa porque:", "options": ["Pode chover no final de semana", "Causa secas e enchentes muito fortes em todo o mundo", "O inverno acaba mais cedo", "Não é perigosa"], "correct": "Causa secas e enchentes muito fortes em todo o mundo", "explanation": "Muda a vida de todo mundo e pode faltar comida para as pessoas."},
    {"question": "De onde vem a energia 'Geotérmica'?", "options": ["Das pedras", "Do calor que vem de dentro da Terra", "Das montanhas", "Do sol"], "correct": "Do calor que vem de dentro da Terra", "explanation": "Em alguns lugares, o calor do fundo da terra é usado para fazer eletricidade."},
    {"question": "Por que não dar salgadinho para os macacos na mata?", "options": ["Porque é caro", "Porque nossa comida faz mal e eles podem morrer", "Porque eles ficam gordinhos", "Não tem problema"], "correct": "Porque nossa comida faz mal e eles podem morrer", "explanation": "Eles têm a comida deles na mata. A nossa tem temperos que o corpo deles não aguenta."},
    {"question": "Reflorestar é:", "options": ["Cortar mato", "Plantar árvores onde a floresta foi destruída", "Fazer cercas", "Pintar a rua de verde"], "correct": "Plantar árvores onde a floresta foi destruída", "explanation": "É devolver o lar dos animais e ajudar o planeta a respirar melhor."},
    {"question": "Dia da Sobrecarga da Terra é quando:", "options": ["É feriado", "Gastamos tudo o que a Terra consegue produzir no ano", "Tem um terremoto", "O sol brilha mais"], "correct": "Gastamos tudo o que a Terra consegue produzir no ano", "explanation": "Significa que estamos vivendo 'no crédito' com o planeta. Isso não dura para sempre."},
    {"question": "Separar o lixo ajuda porque:", "options": ["Deixa a casa limpa", "Facilita a reciclagem e evita que tudo vire sujeira", "O lixeiro gosta", "O lixo fica com cheiro bom"], "correct": "Facilita a reciclagem e evita que tudo vire sujeira", "explanation": "Se misturar resto de comida com papel, o papel não serve mais para reciclar."},
    {"question": "O que faz uma 'Cidade Esponja'?", "options": ["Absorve a água da chuva com parques para não ter enchente", "Sugam o dinheiro", "Limpam o ar", "São feitas de pano"], "correct": "Absorve a água da chuva com parques para não ter enchente", "explanation": "Em vez de cimento em tudo, ela deixa a água entrar na terra como na natureza."},
    {"question": "Queimadas na floresta são ruins por quê?", "options": ["Fazem muita fumaça", "Destroem a vida e jogam muito calor e fumaça no planeta", "Deixam o céu cinza", "Espantam turistas"], "correct": "Destroem a vida e jogam muito calor e fumaça no planeta", "explanation": "O que demorou centenas de anos para crescer vira fumaça em um minuto."},
    {"question": "Se não tem coleta de recicláveis na sua rua, o que fazer?", "options": ["Jogar no lixo comum", "Levar até um posto de coleta (PEV)", "Jogar no rio", "Queimar"], "correct": "Levar até um posto de coleta (PEV)", "explanation": "Sempre tem um lugar certo para levar se a gente se esforçar um pouquinho."},
    {"question": "Energia que vem do mar (Marés) usa o quê?", "options": ["O sal", "O movimento de subir e descer da água e das ondas", "Os peixes", "A areia"], "correct": "O movimento de subir e descer da água e das ondas", "explanation": "A água do mar é muito forte e podemos usar essa força para girar turbinas."},
    {"question": "Barulho demais (Poluição Sonora) faz mal?", "options": ["Não, música é bom", "Sim, estressa humanos e atrapalha animais a se acharem", "Só para os ouvidos", "Só nas grandes cidades"], "correct": "Sim, estressa humanos e atrapalha animais a se acharem", "explanation": "Muitos animais dependem do som para caçar e conversar com seus amigos."},
    {"question": "O Mico-Leão-Dourado é um símbolo porque:", "options": ["É o mais bonito", "Quase sumiu, mas foi salvo por pessoas que cuidaram dele", "Mora em todo lugar", "É um animal doméstico"], "correct": "Quase sumiu, mas foi salvo por pessoas que cuidaram dele", "explanation": "Ele prova que se a gente cuidar, dá para salvar as espécies da extinção."},
    {"question": "O que conta a 'Pegada Hídrica'?", "options": ["Passos na água", "Toda a água gasta para fazer o que você usa (roupas, comida)", "Quanto você bebe", "A profundidade do rio"], "correct": "Toda a água gasta para fazer o que você usa (roupas, comida)", "explanation": "Gasta-se muita água para fabricar um jeans ou um hambúrguer, não só no banho."},
    {"question": "Lâmpadas de LED são boas por quê?", "options": ["Brilham mais", "Gastam bem menos energia e duram muito tempo", "São baratas", "São de plástico"], "correct": "Gastam bem menos energia e duram muito tempo", "explanation": "Quanto menos energia a gente gasta, menos poluímos o planeta."},
    {"question": "Restos de frutas e legumes são chamados de lixo:", "options": ["Plástico", "Orgânico", "Papel", "Perigoso"], "correct": "Orgânico", "explanation": "Eles apodrecem e podem virar adubo para novas plantas."},
    {"question": "Respirar ar sujo ataca qual parte do corpo?", "options": ["A barriga", "Os pulmões (respiração)", "Os ossos", "Os ouvidos"], "correct": "Os pulmões (respiração)", "explanation": "A fumaça entra no corpo e causa tosses e doenças chatas."},
    {"question": "Viajar respeitando a natureza e as pessoas locais é:", "options": ["Viajar de graça", "Turismo Sustentável", "Não viajar", "Ir só para shoppings"], "correct": "Turismo Sustentável", "explanation": "É conhecer o mundo sem deixar lixo ou estragar a cultura de quem mora lá."},
    {"question": "Cientistas do clima (IPCC) servem para:", "options": ["Fazer previsões do tempo", "Dar alertas sobre como o planeta está mudando", "Estudar estrelas", "Inventar vacinas"], "correct": "Dar alertas sobre como o planeta está mudando", "explanation": "Eles são os 'médicos' da Terra que nos avisam quando ela está doente."},
    {"question": "A melhor 'máquina' para se mover sem poluir é:", "options": ["Carro elétrico", "Bicicleta", "Skate voador", "Ônibus"], "correct": "Bicicleta", "explanation": "A bike usa só a sua energia, não faz barulho e é super divertida."},
    {"question": "Planejar casas e hortas para serem iguais à natureza é:", "options": ["Arquitetura", "Permacultura (Design Sustentável)", "Estilo", "Horticultura"], "correct": "Permacultura (Design Sustentável)", "explanation": "É fazer tudo funcionar junto: a casa, as plantas e a água em equilíbrio."},
    {"question": "Jogar comida fora é um problemão porque:", "options": ["A comida fica triste", "Gastou-se água, terra e energia à toa para produzir", "O lixo fica cheio", "Não é problema"], "correct": "Gastou-se água, terra e energia à toa para produzir", "explanation": "Cada pedaço de comida que vai pro lixo é um pedaço do planeta que foi jogado fora."},
    {"question": "O que é aquela sensação boa de estar no meio das árvores?", "options": ["Felicidade", "Conexão natural com a vida (Biofilia)", "Medo", "Sono"], "correct": "Conexão natural com a vida (Biofilia)", "explanation": "Nosso corpo se sente bem e calmo perto do verde porque viemos da natureza."},
    {"question": "Quem cria as regras para proteger a natureza no Brasil?", "options": ["A polícia", "Ministério do Meio Ambiente", "As lojas", "Os prefeitos"], "correct": "Ministério do Meio Ambiente", "explanation": "Eles decidem o que pode ou não ser feito para manter nossas florestas vivas."},
    {"question": "Telhados com grama e plantas ajudam a:", "options": ["Esconder a casa", "Deixar a casa fresquinha e segurar água da chuva", "Plantar milho", "Ficar pesado"], "correct": "Deixar a casa fresquinha e segurar água da chuva", "explanation": "É como colocar um 'chapéu de plantas' na casa para não precisar de ar-condicionado."},
    {"question": "Qual a melhor ação para ajudar o mundo hoje?", "options": ["Esperar os outros", "Mudar pequenos hábitos e ensinar seus amigos", "Nada, o mundo já era", "Comprar tudo novo"], "correct": "Mudar pequenos hábitos e ensinar seus amigos", "explanation": "Se todo mundo fizer um pouquinho, o resultado no final é gigante!"}
]

# Inicialização do Estado da Sessão
if 'game_state' not in st.session_state:
    st.session_state.game_state = 'start'
    st.session_state.player_name = ''
    st.session_state.score = 0
    st.session_state.current_idx = 0
    st.session_state.questions = []
    st.session_state.answers = []
    st.session_state.show_feedback = False

def start_game(name):
    st.session_state.player_name = name.strip() if name.strip() else "Eco-Guerreiro(a)"
    st.session_state.questions = random.sample(ALL_QUESTIONS, 10)
    # Embaralha as opções de cada pergunta sorteada
    for q in st.session_state.questions:
        random.shuffle(q['options'])
    st.session_state.current_idx = 0
    st.session_state.score = 0
    st.session_state.answers = []
    st.session_state.game_state = 'playing'
    st.session_state.show_feedback = False

# --- TELA INICIAL ---
if st.session_state.game_state == 'start':
    st.title("🌱 EcoDesafio 2.0")
    st.subheader("O jogo que testa seu conhecimento ambiental!")
    st.write("Preparado para encarar 10 desafios sobre o nosso planeta?")
    
    player_input = st.text_input("Qual é o seu nome?", value=st.session_state.player_name, placeholder="Digite seu nome aqui...")
    
    if st.button("Começar Missão", type="primary"):
        if player_input.strip():
            start_game(player_input)
            st.rerun()
        else:
            st.warning("Por favor, digite o seu nome antes de começar!")

# --- TELA DE JOGO ---
elif st.session_state.game_state == 'playing':
    q = st.session_state.questions[st.session_state.current_idx]
    
    st.progress(st.session_state.current_idx / 10)
    st.write(f"**Jogador(a): {st.session_state.player_name}** | **Pergunta {st.session_state.current_idx + 1} de 10**")
    st.divider()
    
    st.markdown(f"### {q['question']}")
    
    if not st.session_state.show_feedback:
        with st.form("quiz_form"):
            user_choice = st.radio("Escolha uma opção:", q['options'], index=None)
            submitted = st.form_submit_button("Confirmar Resposta")
            
            if submitted:
                if user_choice:
                    is_correct = user_choice == q['correct']
                    if is_correct:
                        st.session_state.score += 1
                    
                    st.session_state.answers.append({
                        "question": q['question'],
                        "user": user_choice,
                        "correct": q['correct'],
                        "is_correct": is_correct,
                        "explanation": q['explanation']
                    })
                    st.session_state.show_feedback = True
                    st.rerun()
                else:
                    st.warning("Por favor, selecione uma opção!")
    else:
        last_ans = st.session_state.answers[-1]
        if last_ans['is_correct']:
            st.success(f"✨ Mandou bem, {st.session_state.player_name}! Resposta Correta!")
        else:
            st.error(f"❌ Errou, {st.session_state.player_name}! A resposta certa era: {last_ans['correct']}")
        
        st.markdown(f"""<div class='explanation-box'>💡 <b>Dica:</b> {q['explanation']}</div>""", unsafe_allow_html=True)
        
        if st.button("Próxima Pergunta"):
            if st.session_state.current_idx < 9:
                st.session_state.current_idx += 1
                st.session_state.show_feedback = False
                st.rerun()
            else:
                st.session_state.game_state = 'summary'
                st.rerun()

# --- TELA DE RESUMO ---
elif st.session_state.game_state == 'summary':
    st.title(f"🏆 Fim da Missão, {st.session_state.player_name}!")
    st.metric("Sua Pontuação", f"{st.session_state.score} / 10")
    
    if st.session_state.score >= 8:
        st.balloons()
        st.success(f"Parabéns, {st.session_state.player_name}! Você é um Eco-Guerreiro lendário!")
    elif st.session_state.score >= 5:
        st.info(f"Muito bom, {st.session_state.player_name}! Mas ainda dá para aprender mais.")
    else:
        st.warning(f"O planeta precisa de você, {st.session_state.player_name}! Que tal revisar o que errou?")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Jogar Novamente"):
            start_game(st.session_state.player_name)
            st.rerun()
    with col2:
        if st.button("Ver Relatório Detalhado"):
            st.session_state.game_state = 'details'
            st.rerun()

# --- TELA DE DETALHES ---
elif st.session_state.game_state == 'details':
    st.title(f"📊 Relatório de {st.session_state.player_name}")
    
    for i, ans in enumerate(st.session_state.answers):
        with st.container():
            if ans['is_correct']:
                st.markdown(f"#### ✅ Pergunta {i+1}")
                st.write(f"**{ans['question']}**")
                st.write(f"Sua escolha: *{ans['user']}*")
            else:
                st.markdown(f"#### ❌ Pergunta {i+1}")
                st.write(f"**{ans['question']}**")
                st.markdown(f"Sua resposta: :red[{ans['user']}]")
                st.markdown(f"Resposta certa: :green[{ans['correct']}]")
            
            st.markdown(f"""<div class='explanation-box'>{ans['explanation']}</div>""", unsafe_allow_html=True)
            st.divider()
            
    if st.button("Voltar ao Início"):
        st.session_state.game_state = 'start'
        st.rerun()
