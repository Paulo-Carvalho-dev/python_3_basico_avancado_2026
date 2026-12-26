"""
Quero que faça um programa em Python que saida quando
o carro passou no radar e quando ele passou acima da velocidade
e se foi multado ou não.
"""

velocidade_atual_do_carro = 85
km_em_que_o_carro_esta_estrada = 101

VELOCIDADE_MAXIMA_DO_RADAR = 80 # PERIGO NÃO ULTRAPASSE
LOCAL_DO_RADAR_NA_ESTRADA = 100
FAIXA_DO_RADAR = 1

velocidade_carro_acima_do_permitido = velocidade_atual_do_carro > VELOCIDADE_MAXIMA_DO_RADAR

carro_passou_no_radar = km_em_que_o_carro_esta_estrada >= (LOCAL_DO_RADAR_NA_ESTRADA - FAIXA_DO_RADAR) and \
    km_em_que_o_carro_esta_estrada <= (LOCAL_DO_RADAR_NA_ESTRADA + FAIXA_DO_RADAR)

carro_multado = velocidade_carro_acima_do_permitido and carro_passou_no_radar

if velocidade_carro_acima_do_permitido:
    print('Carro acima da velocidade.')


if carro_passou_no_radar:
    print('Carro passou no radar.')


if carro_multado:
    print('Carro multado!')