
import os

caminho=os.path.join(os.path.expanduser('~'),'Desktop/pasta')
ok=[f for f in os.listdir(caminho) if f.endswith('.txt')]
if not ok:
    print('ok deu algo errado nenhum arquivo encontrado... ')
else:
    print('vamos continuar..')
    for x in ok:
        juntar=os.path.join(caminho,x)
        print(juntar)
        with open(juntar,'r') as f:
            lendo=f.read()
            print('lendo....')
            print(lendo[:300])
    input('pressione enter para continuar...')
    
            
      


   

