"""
Quero que faça um programa em Python que saida quando
o carro passou no radar e quando ele passou acima da velocidade
e se foi multado ou não.
"""

velocidade_atual_do_carro = 85
km_em_que_o_carro_esta = 100

VELOCIDADE_MAXIMA_DO_RADAR = 85 # PERIGO NÃO ULTRAPASSE
LOCAL_DO_RADAR_NA_ESTRADA = 100
FAIXA_DO_RADAR = 1

if velocidade_atual_do_carro > VELOCIDADE_MAXIMA_DO_RADAR:
    print('Carro acima do permitido')

