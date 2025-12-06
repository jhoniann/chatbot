                          # SIMULAÇÃO DE CHATBOT
import re

print('Bem-vindo à nossa loja!')

while True:

    msg = input('No que deseja ajuda? Ou deseja as opções? ').lower()

    if msg == 'sair':
        print('Finalizando atendimento...')
        break

    # Atendimento
    if re.search(r'atendimento|pessoa|atendente|suporte', msg):
        print('Ok, irei te passar para algum de nossos atendentes.')

    # Produtos
    elif msg == 'produtos':
        print('''Lista de produtos:
1 - Produto A
2 - Produto B
3 - Produto C
4 - Produto D''')

    # Horário
    elif re.search(r'horario|hora|abre|funcionamento|aberto', msg):
        print('Funcionamos das 09:00 às 18:00.')

    # Problema
    elif re.search(r'problema|erro|defeito|quebrado', msg):
        print('Aguarde, redirecionando para técnicos.')

    # Localização  (sem barra no final!)
    elif re.search(r'local|endereço|endereco|rua', msg):
        print('Rua João Pedro, número 89, São Paulo.')

    else:
        print('Não consegui entender. Poderia repetir?')

