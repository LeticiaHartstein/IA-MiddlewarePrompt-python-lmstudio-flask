import lmstudio as lms
from flask import Flask, request, render_template

app = Flask(__name__)



#-------------------------------------------------------------------------------------------------------
model = lms.llm('google/gemma-3-1b')
# modelo, se sertifique de baixar exatamente este modelo
#-------------------------------------------------------------------------------------------------------

#prompt qual define a função que a ia ira simular e parametros de resposta
prompt = "Você é um instrutor de escola, seu objetivo é passar uma resposta a qualquer pergunta de forma simples e resumida, o ideal é que não tenha mais de 6 linhas, NÃO coloque qualuqer outra formatação em sua resposta. Se você tiver feito tudo corretamente, adicione: 'Aqui vai sua resposta' no começo de sua mensagem"

#listas para armazenar perguntas e respostas
lista_de_perguntas = []
lista_de_respostas =[]

#se não tiver o arquivo, irá cria-lo para armazenar as perguntas e respostas
try:
    with open("RelatorioQ&A.txt", "x") as file:
        file.write("Reltorio de perguntas e respostas - teste \n ")

except FileExistsError:
    print("")


@app.route("/", methods = [ 'GET', 'POST'])
def form():
    
    if request.method == 'POST':
        #resebendo informações passadas pelo método POST
        pergunta = request.form['pergunta']
        pergunta_f = f"{prompt} seu aluno acaba de perguntar: {pergunta}" #juntando o prompt com a pergunta do usuário
        respond = model.respond(pergunta_f) #envia informação para a ia


        lista_de_respostas.append(respond)
        lista_de_perguntas.append(pergunta)
        lista_resposta_e_perguntas =list( zip(lista_de_perguntas,lista_de_respostas)) #junta as listas de perguntas e respostas usando zip(qual é esvaziado após ter as informações acessadas) e converte para list 
        
        with open("RelatorioQ&A.txt", "a+") as file: # abre o arquivo com permissão para ler e escrever (começa na ultima linha)
            file.write(str(lista_resposta_e_perguntas)) #converte a lista para string (precisa ser string, já que list não é aceito)
            file.seek(0) #o ponteiro passa a ler a primeira linha do arquivo
            doc = file.readlines() #le o arquivo || está váriavel é usada para exibir o conteúdo escrito 

        return render_template('formBasico.html', resposta = respond, pergunta = pergunta, pergunta_e_resposta = lista_resposta_e_perguntas, doc =doc)
    
    else:
        return render_template('formBasico.html')

if __name__ == '__main__':
    app.run()
