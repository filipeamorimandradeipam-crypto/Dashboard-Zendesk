"""
Knowledge base for the Dress To AI Call Answerer.
All FAQ content extracted from the Dress To help center (dressto.com).
"""

KNOWLEDGE_BASE = {
    "empresa": {
        "nome": "Dress To",
        "razao_social": "Dress To Clothing Boutique Ltda",
        "site": "https://www.dressto.com.br",
        "sac": "0800-021-8081",
        "whatsapp": "(21) 2626-5616",
        "whatsapp_link": "https://api.whatsapp.com/send?phone=552126265616",
        "email": "atendimento@dressto.com.br",
        "horario": "Segunda a sexta-feira, das 09h às 18h",
        "troca_facil_url": "https://dressto.troquefacil.com.br/",
        "consultores_solares_url": "https://consultoressolares.dressto.com.br/",
    },
    "categorias": [
        {
            "id": "pedido",
            "titulo": "Pedido",
            "descricao": "Acompanhamento, status e cancelamento",
            "artigos": [
                {
                    "pergunta": "Como sei quando o meu pedido foi aprovado?",
                    "resposta": (
                        "Assim que o pagamento for confirmado, você receberá um "
                        "e-mail informando que o pedido foi aprovado. Você pode "
                        "acompanhar o status pelo site, acessando Minha Conta, "
                        "depois Meus Pedidos. O prazo de aprovação varia conforme "
                        "a forma de pagamento: cartão de crédito costuma ser "
                        "aprovado rapidamente, enquanto boleto bancário pode levar "
                        "até 3 dias úteis após o pagamento."
                    ),
                },
                {
                    "pergunta": "Como rastrear o meu pedido?",
                    "resposta": (
                        "Para acompanhar o status do seu pedido, faça login no "
                        "site e clique em Meus Pedidos. É lá que você vai acessar "
                        "o rastreamento e acompanhar a evolução. Use o mesmo "
                        "e-mail da compra para verificar o pedido. Todas as "
                        "atualizações são enviadas por e-mail."
                    ),
                },
                {
                    "pergunta": "Posso cancelar meu pedido?",
                    "resposta": (
                        "Sim! Entre em contato com nosso time pelo WhatsApp "
                        "(21) 2626-5616 ou pelo e-mail atendimento@dressto.com.br "
                        "o mais rápido possível. O cancelamento pode ser realizado "
                        "desde que o pedido ainda não tenha sido despachado. Após "
                        "o envio, será necessário recusar a entrega ou solicitar a "
                        "devolução."
                    ),
                },
                {
                    "pergunta": "Meu pagamento foi aprovado. Por que ainda não tenho rastreio?",
                    "resposta": (
                        "A Dress To tem até 3 dias úteis para realizar a expedição "
                        "após a confirmação do pagamento. O código de rastreio é "
                        "gerado e enviado por e-mail assim que o pedido sai do "
                        "nosso centro de distribuição. Verifique sua caixa de spam."
                    ),
                },
                {
                    "pergunta": "Meu pedido está atrasado. Como proceder?",
                    "resposta": (
                        "Lamentamos o inconveniente! Atrasos podem ocorrer por "
                        "condições climáticas, tráfego nos aeroportos, greve dos "
                        "Correios ou outros motivos de força maior. Entre em "
                        "contato pelo WhatsApp (21) 2626-5616 para verificarmos "
                        "o status junto à transportadora."
                    ),
                },
                {
                    "pergunta": "Recebi meu pedido incompleto. Como devo proceder?",
                    "resposta": (
                        "Seu pedido pode ter sido dividido em mais de um pacote, "
                        "com entregas em datas diferentes. Verifique o status em "
                        "Minha Conta, Meus Pedidos, para conferir se há mais "
                        "envios a caminho. Se mesmo assim estiver incompleto, "
                        "entre em contato pelo SAC 0800-021-8081 ou WhatsApp "
                        "(21) 2626-5616."
                    ),
                },
                {
                    "pergunta": "O que é o status Problemas Fiscais do meu pedido?",
                    "resposta": (
                        "O status Problemas Fiscais indica que a mercadoria foi "
                        "retida pela fiscalização durante o transporte, geralmente "
                        "por questões tributárias entre estados. Nossa equipe já "
                        "está ciente e trabalhando para resolver. Entre em contato "
                        "com nosso atendimento para acompanhar."
                    ),
                },
                {
                    "pergunta": "Como verificar meu histórico de pedidos?",
                    "resposta": (
                        "Para visualizar seu histórico, faça login no site e "
                        "clique em Meus Pedidos. Para pedidos antigos, anteriores "
                        "a dezembro de 2018, entre em contato com nosso SAC pelo "
                        "0800-021-8081."
                    ),
                },
            ],
        },
        {
            "id": "pagamento",
            "titulo": "Pagamento",
            "descricao": "Formas de pagamento, cupons, cashback e notas fiscais",
            "artigos": [
                {
                    "pergunta": "Quais são as formas de pagamento?",
                    "resposta": (
                        "Aceitamos: Cartão de Crédito (Visa, Mastercard, Amex, "
                        "Elo, Hipercard), PIX com 5% de desconto à vista, PIX "
                        "parcelado em até 4x sem juros, Boleto Bancário e "
                        "Vale-troca. Parcelamento em até 6x sem juros no cartão."
                    ),
                },
                {
                    "pergunta": "Posso pagar com mais de um cartão?",
                    "resposta": (
                        "Sim! É possível utilizar mais de um cartão de crédito. "
                        "Na hora do pagamento, selecione a opção de utilizar dois "
                        "cartões e insira os dados de cada um."
                    ),
                },
                {
                    "pergunta": "Cupom de Primeira Compra",
                    "resposta": (
                        "O cupom de primeira compra é enviado por e-mail aos "
                        "clientes que se cadastram na newsletter. É limitado a "
                        "uma compra por CPF, não cumulativo com outras promoções. "
                        "Insira o código no campo Cupom de Desconto no carrinho. "
                        "Use o cupom BEMVINDA15 para 15% OFF na primeira compra."
                    ),
                },
                {
                    "pergunta": "Cashback",
                    "resposta": (
                        "O cashback é válido somente em peças da coleção vigente. "
                        "O desconto máximo é de 30% off. Não é acumulativo com "
                        "outros descontos. Para usar, faça login e na finalização "
                        "do pedido, na tela de pagamentos, será exibido o saldo "
                        "disponível. O cashback é de uso único — se não utilizar "
                        "o valor total, perde o saldo restante."
                    ),
                },
                {
                    "pergunta": "Como faço para utilizar meu vale-troca?",
                    "resposta": (
                        "O vale-troca funciona como forma de pagamento. Na página "
                        "de pagamento, clique em inserir vale-troca. O valor será "
                        "subtraído do total. O vale tem validade de até 60 dias. "
                        "É necessário estar cadastrado com o mesmo e-mail e CPF "
                        "do pedido original. Se não utilizar no prazo, entre em "
                        "contato para renovação."
                    ),
                },
                {
                    "pergunta": "Como faço para usar o meu cupom de desconto?",
                    "resposta": (
                        "Insira o código do cupom no campo Cupom de Desconto no "
                        "carrinho de compras ou na página de revisão do pedido e "
                        "clique em ok. O desconto será aplicado automaticamente. "
                        "Os cupons geralmente não são cumulativos com outras "
                        "promoções."
                    ),
                },
                {
                    "pergunta": "Meu pedido não foi aprovado. Como proceder?",
                    "resposta": (
                        "A não aprovação pode ocorrer por dados do cartão "
                        "incorretos, limite insuficiente ou restrições do emissor. "
                        "Tente novamente verificando os dados do cartão. Se "
                        "persistir, entre em contato com a operadora ou tente "
                        "outra forma de pagamento."
                    ),
                },
                {
                    "pergunta": "Quando meu estorno entrará na fatura do cartão?",
                    "resposta": (
                        "O prazo para estorno no cartão de crédito é de até 90 "
                        "dias a partir da data de cancelamento, conforme prazo da "
                        "operadora. Para transferência bancária ou PIX, o valor é "
                        "creditado em até 7 dias úteis."
                    ),
                },
                {
                    "pergunta": "Posso alterar a forma de pagamento após fechar o pedido?",
                    "resposta": (
                        "Não é possível alterar a forma de pagamento de um pedido "
                        "já finalizado. Será necessário cancelar o pedido atual e "
                        "realizar uma nova compra com a forma de pagamento "
                        "desejada. Entre em contato com nosso SAC para solicitar "
                        "o cancelamento."
                    ),
                },
                {
                    "pergunta": "Como vou receber minha Nota Fiscal Eletrônica?",
                    "resposta": (
                        "A Nota Fiscal Eletrônica é enviada para o e-mail "
                        "cadastrado quando o pedido é faturado e despachado. "
                        "Verifique sua caixa de spam. Para solicitar uma segunda "
                        "via, entre em contato com nosso SAC."
                    ),
                },
                {
                    "pergunta": "Como receber uma 2ª via da nota fiscal?",
                    "resposta": (
                        "Entre em contato com nosso time de atendimento informando "
                        "o número do pedido. Enviaremos a nota fiscal para o "
                        "e-mail cadastrado."
                    ),
                },
                {
                    "pergunta": "O que é DANFE?",
                    "resposta": (
                        "DANFE é o Documento Auxiliar da Nota Fiscal Eletrônica. "
                        "É um documento simplificado que acompanha o produto "
                        "durante o transporte e serve como comprovante fiscal. "
                        "A DANFE não substitui a NF-e, que é o documento fiscal "
                        "digital completo enviado por e-mail."
                    ),
                },
                {
                    "pergunta": "Carta de Cancelamento",
                    "resposta": (
                        "Se precisar de uma carta de cancelamento formal, entre "
                        "em contato com nosso SAC pelo 0800-021-8081 ou pelo "
                        "e-mail atendimento@dressto.com.br, informando o número "
                        "do pedido e os dados do titular da compra."
                    ),
                },
                {
                    "pergunta": "10% Código de vendedora",
                    "resposta": (
                        "O desconto de 10% com o código de vendedora só é válido "
                        "para peças de coleções vigentes. Não é acumulativo com "
                        "outras promoções. Insira o código da sua vendedora no "
                        "campo indicado durante o pagamento."
                    ),
                },
            ],
        },
        {
            "id": "entrega",
            "titulo": "Entrega",
            "descricao": "Prazos, frete grátis, entrega expressa e retirada",
            "artigos": [
                {
                    "pergunta": "Qual o prazo de entrega?",
                    "resposta": (
                        "O prazo é informado na modalidade de entrega escolhida e "
                        "conta a partir do primeiro dia útil após a expedição. A "
                        "Dress To tem até 3 dias úteis para expedir após a "
                        "confirmação do pagamento. Entregas são feitas de segunda "
                        "a sexta, de 8h às 18h, podendo se estender até 19h. "
                        "Alguém precisa estar no endereço para receber."
                    ),
                },
                {
                    "pergunta": "Entrega Super Expressa",
                    "resposta": (
                        "A entrega super expressa é válida para pedidos aprovados "
                        "até 11h da manhã, entregues no mesmo dia até 22h. Pedidos "
                        "após esse horário são entregues no próximo dia útil. "
                        "Válido apenas para RJ e Niterói, somente para peças do "
                        "centro de distribuição."
                    ),
                },
                {
                    "pergunta": "Frete Grátis - Código de vendedora",
                    "resposta": (
                        "Frete grátis em compras acima de R$500 com código de "
                        "vendedora, somente para peças do centro de distribuição. "
                        "Selecione o tipo de frete disponível para sua região na "
                        "finalização. Se a peça sair de loja física, o frete será "
                        "cobrado proporcional."
                    ),
                },
                {
                    "pergunta": "A Dress To entrega em todo Brasil?",
                    "resposta": (
                        "Sim! A Dress To realiza entregas em todo o território "
                        "nacional através dos Correios e transportadoras parceiras."
                    ),
                },
                {
                    "pergunta": "CEP indisponível",
                    "resposta": (
                        "Se o CEP aparece como indisponível, pode ser por "
                        "restrições logísticas ou de entrega para a região. Entre "
                        "em contato com nosso SAC para verificar alternativas."
                    ),
                },
                {
                    "pergunta": "Posso alterar o endereço de entrega?",
                    "resposta": (
                        "A alteração só pode ser feita enquanto o pedido ainda não "
                        "foi despachado. Entre em contato o mais rápido possível "
                        "pelo WhatsApp (21) 2626-5616."
                    ),
                },
                {
                    "pergunta": "Posso agendar uma entrega?",
                    "resposta": (
                        "Não é possível agendar horário para entrega. As entregas "
                        "são feitas durante o horário comercial, de segunda a "
                        "sexta, de 8h às 18h."
                    ),
                },
                {
                    "pergunta": "Posso alterar a forma de entrega?",
                    "resposta": (
                        "A forma de entrega só pode ser alterada antes do despacho "
                        "do pedido. Entre em contato com nosso atendimento "
                        "imediatamente."
                    ),
                },
                {
                    "pergunta": "Em caso de ausência no local de entrega, o que acontece?",
                    "resposta": (
                        "Se não houver ninguém, a transportadora fará novas "
                        "tentativas. Após tentativas sem sucesso, o pedido pode "
                        "retornar ao centro de distribuição. Se seguiu pelos "
                        "Correios, poderá ficar disponível para retirada em uma "
                        "agência por até 7 dias corridos. Basta ir com documento "
                        "com foto."
                    ),
                },
                {
                    "pergunta": "A entrega pode ser recebida por terceiros?",
                    "resposta": (
                        "Sim, a entrega pode ser recebida por outra pessoa no "
                        "endereço. Basta que a pessoa assine o comprovante de "
                        "recebimento."
                    ),
                },
                {
                    "pergunta": "O que verificar no ato da entrega?",
                    "resposta": (
                        "Verifique se a embalagem está em perfeitas condições, "
                        "sem avarias, violação ou umidade, e se o pedido está de "
                        "acordo com o solicitado. Recuse imediatamente o "
                        "recebimento caso a embalagem esteja violada ou o pedido "
                        "em desacordo."
                    ),
                },
                {
                    "pergunta": "O que fazer em caso de problemas na entrega?",
                    "resposta": (
                        "Se o pedido for extraviado, o reenvio ou cancelamento "
                        "será realizado após confirmação do extravio pela "
                        "transportadora, em 5 a 7 dias úteis. Para qualquer "
                        "problema, entre em contato pelo SAC 0800-021-8081 ou "
                        "WhatsApp (21) 2626-5616."
                    ),
                },
            ],
        },
        {
            "id": "troca",
            "titulo": "Troca e Devolução",
            "descricao": "Política de trocas, devoluções e vale-troca",
            "artigos": [
                {
                    "pergunta": "Como realizar uma troca ou devolução?",
                    "resposta": (
                        "Acesse o Troca Fácil em dressto.troquefacil.com.br. "
                        "Digite o número do pedido ou CPF/e-mail. Selecione os "
                        "itens para devolver, o motivo da troca e o método de "
                        "envio. Você receberá o código de postagem por e-mail. "
                        "Poste em uma agência dos Correios. O prazo é de 15 dias "
                        "corridos para troca (vale-compra) e 30 dias para "
                        "devolução (estorno), a contar da data de entrega. O "
                        "produto não pode ter sinais de uso ou lavagem e deve "
                        "estar com etiqueta. Não fazemos reservas de peças nem "
                        "trocamos peças por outras peças."
                    ),
                },
                {
                    "pergunta": "Como realizar uma Devolução?",
                    "resposta": (
                        "O prazo é de 30 dias corridos a partir da entrega. "
                        "Acesse dressto.troquefacil.com.br, selecione Devolver e "
                        "siga as instruções. Após recebermos a peça, pedimos até "
                        "12 dias úteis para notificar sobre o estorno. O prazo "
                        "para confirmação é de 20 dias úteis. A operadora de "
                        "cartão tem prazo de até 90 dias para creditar o valor."
                    ),
                },
                {
                    "pergunta": "Troca/Devolução: Pedidos pagos em vale-troca",
                    "resposta": (
                        "Para pedidos com vale-troca, o crédito será gerado como "
                        "um novo vale-troca. Após optar pelo vale-troca, a ação "
                        "não poderá ser alterada para reembolso."
                    ),
                },
                {
                    "pergunta": "Posso trocar meu pedido da loja física na loja online?",
                    "resposta": (
                        "A troca de produtos da loja física deve ser feita na "
                        "própria loja. Pedidos da loja online seguem a política "
                        "de troca do e-commerce pelo portal Troca Fácil."
                    ),
                },
                {
                    "pergunta": "Posso trocar meu pedido da loja online em uma loja física?",
                    "resposta": (
                        "A troca de produtos da loja online deve ser feita pelo "
                        "portal Troca Fácil. Consulte nosso SAC para verificar "
                        "possibilidades de troca em loja física específica."
                    ),
                },
                {
                    "pergunta": "Como faço para utilizar meu vale-troca?",
                    "resposta": (
                        "Na página de pagamento, clique em inserir vale-troca. "
                        "O valor será subtraído do total. O vale tem validade de "
                        "60 dias. É necessário estar cadastrado com o mesmo e-mail "
                        "e CPF do pedido original."
                    ),
                },
                {
                    "pergunta": "Promoção Leve 3 e Pague 2",
                    "resposta": (
                        "Confira as regras da promoção na página da campanha no "
                        "site. Condições válidas enquanto durarem os estoques, "
                        "sujeita a alterações sem aviso prévio."
                    ),
                },
                {
                    "pergunta": "Promoção BAZAR 70%",
                    "resposta": (
                        "Os produtos do Bazar com até 70% de desconto seguem as "
                        "mesmas regras de troca e devolução da loja. Verifique "
                        "condições na página da campanha."
                    ),
                },
                {
                    "pergunta": "Brinde Bolsa acima de R$ 1.600",
                    "resposta": (
                        "Em compras acima de R$ 1.600, ganhe uma bolsa exclusiva "
                        "como brinde! Confira condições e disponibilidade na "
                        "página da promoção. Válido enquanto durarem os estoques."
                    ),
                },
            ],
        },
        {
            "id": "produtos",
            "titulo": "Produtos",
            "descricao": "Tamanhos, disponibilidade, defeitos e termos de uso",
            "artigos": [
                {
                    "pergunta": "Como descubro meu tamanho nos produtos?",
                    "resposta": (
                        "Use nosso Provador Virtual na página do produto, inserindo "
                        "suas medidas exatas. As modelos das fotos sempre vestem "
                        "tamanho P / 16 / 36. Também disponibilizamos o Guia de "
                        "Medidas com as medidas em centímetros de cada tamanho na "
                        "página do produto."
                    ),
                },
                {
                    "pergunta": "Como saber se um produto está disponível?",
                    "resposta": (
                        "Nosso estoque é dinâmico. A disponibilidade é exibida na "
                        "página do produto. Se o tamanho desejado não aparece, "
                        "está temporariamente esgotado. Entre em contato com o "
                        "SAC para verificar possibilidades de reposição."
                    ),
                },
                {
                    "pergunta": "Produto com defeito. O que fazer?",
                    "resposta": (
                        "Entre em contato com nosso SAC pelo 0800-021-8081 ou "
                        "WhatsApp (21) 2626-5616, informando o número do pedido "
                        "e enviando fotos do defeito. A troca por defeito segue "
                        "as condições da política de troca e o prazo do Código de "
                        "Defesa do Consumidor."
                    ),
                },
                {
                    "pergunta": "Retirada em loja",
                    "resposta": (
                        "A Dress To oferece retirada em loja. Selecione essa opção "
                        "no checkout e retire na loja de sua preferência. Retire "
                        "na loja e ganhe 15% OFF na próxima compra!"
                    ),
                },
                {
                    "pergunta": "Termos de Uso",
                    "resposta": (
                        "O conteúdo do site é propriedade da Dress To Clothing "
                        "Boutique Ltda. Nenhum conteúdo pode ser reproduzido sem "
                        "consentimento. A Dress To pode corrigir erros tipográficos "
                        "ou de preço a qualquer momento. Alguns produtos podem não "
                        "estar disponíveis em todos os canais."
                    ),
                },
            ],
        },
    ],
}


def get_full_knowledge_text() -> str:
    """Returns the full knowledge base as formatted text for the AI system prompt."""
    lines = []
    info = KNOWLEDGE_BASE["empresa"]
    lines.append("=== INFORMAÇÕES DA EMPRESA ===")
    lines.append(f"Nome: {info['nome']}")
    lines.append(f"Site: {info['site']}")
    lines.append(f"SAC: {info['sac']}")
    lines.append(f"WhatsApp: {info['whatsapp']}")
    lines.append(f"E-mail: {info['email']}")
    lines.append(f"Horário: {info['horario']}")
    lines.append(f"Portal de Trocas: {info['troca_facil_url']}")
    lines.append("")

    for categoria in KNOWLEDGE_BASE["categorias"]:
        lines.append(f"=== {categoria['titulo'].upper()} ===")
        lines.append(f"({categoria['descricao']})")
        lines.append("")
        for artigo in categoria["artigos"]:
            lines.append(f"P: {artigo['pergunta']}")
            lines.append(f"R: {artigo['resposta']}")
            lines.append("")

    return "\n".join(lines)


def search_knowledge(query: str) -> list[dict]:
    """Search the knowledge base for articles matching the query."""
    query_lower = query.lower()
    results = []
    for categoria in KNOWLEDGE_BASE["categorias"]:
        for artigo in categoria["artigos"]:
            pergunta = artigo["pergunta"].lower()
            resposta = artigo["resposta"].lower()
            if query_lower in pergunta or query_lower in resposta:
                results.append(
                    {
                        "categoria": categoria["titulo"],
                        "pergunta": artigo["pergunta"],
                        "resposta": artigo["resposta"],
                    }
                )
    return results
