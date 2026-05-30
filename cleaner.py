from pathlib import Path
import datetime
import shutil
# 1. ESTRUTURAS DE DADOS E CONFIGURAÇÕES
inf = list()
pasta_criada = set()
meses_traduzidos = {'01': '01_Janeiro', '02' : '02_Fevereiro', '03' : '03_Março', '04' : '04_Abril', '05': '05_Maio', '06': '06_Junho', '07': '07_Julho', '08': '08_Agosto', '09': '09_Setembro', '10': '10_Outubro', '11': '11_Novembro', '12': '12_Dezembro'}

# 2. INTERAÇÃO COM O USUÁRIO
caminho_usuario_origem = str(input('Digite o caminho completo da pasta que deseja ORGANIZAR: '))
caminho_usuario_destino = str(input('Digite o caminho completo da pasta de DESTINO dos arquivos: '))

pasta_organizar = Path(caminho_usuario_origem)
pasta_destino = Path(caminho_usuario_destino)

# 3. VALIDAÇÃO INDIVIDUAL DE PASTAS (Mensagens de erro claras)
if not pasta_organizar.exists():
    print(f'Erro: A pasta de origem {pasta_organizar} não existe! Verifique os erros e tente novamente.')

elif not pasta_destino.exists():
    print(f'Erro: A pasta de destino {pasta_destino} não existe! Verifique os erros e tente novamente.')

else:
    # 4. PROCESSAMENTO E MOVIMENTAÇÃO DOS ATIVOS
    for x in pasta_organizar.iterdir():
        try:
            # Pega ano e mês de modificação para separação
            timestamp = x.stat().st_mtime
            data_arquivo = datetime.datetime.fromtimestamp(timestamp)
            ano = data_arquivo.strftime("%Y")
            numero_mes = data_arquivo.strftime("%m")
            nome_mes = meses_traduzidos[numero_mes]

            # Cria as pastas conforme o ano e mês de modificação do arquivo
            pasta_final_arquivo = pasta_destino / ano / nome_mes
            if pasta_final_arquivo not in pasta_criada:
                pasta_final_arquivo.mkdir(parents=True, exist_ok=True)
                pasta_criada.add(pasta_final_arquivo)

            # Evita sobrescrever arquivo/pasta com mesmo nome
            destino_arquivo = pasta_final_arquivo / x.name
            if destino_arquivo.exists():
                stem      = x.stem
                suffix    = x.suffix
                contador  = 1
                while destino_arquivo.exists():
                    destino_arquivo = pasta_final_arquivo / f"{stem}_{contador}{suffix}"
                    contador += 1
            # Executa a movimentação no sistema
            shutil.move(str(x), str(destino_arquivo))
            inf.append(destino_arquivo)
            print(f'✔ {x.name}  →  {pasta_final_arquivo}')

        except Exception as e:
            print(f'Não foi possível mover o arquivo {x.name}. Erro: {e}')

# 5. FINALIZAÇÃO DO SISTEMA
input('Finalizado! Any key to exit.')