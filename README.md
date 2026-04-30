# IA MiddlewarePrompt
Índice:
<ul>
<li><a href="#res_tec">Técnologias usadas 💻</a></li>
<li><a href="#config">Configuração necessarias ⚙️</a></li>
<li><a href="#diagrama">Diagrama 📝</a></li>
<li><a href="#codigo">Código 💾</a></li>
</ul>

# 💻 Técnologias usadas 💻
<p id="res_tec">Fiz o uso de três técnologias diferentes:</p>
<ol>
  <li>Python: receber, enviar e armazenar informações</li>
  <li>Flask: para integrar o python com o html, permitindo enviar e receber informações </li>
  <li>Lmstudio: IA local, fiz o uso de sua api em Python</li>
</ol>

# ⚙️ Configuração necessarias ⚙️
<p>Veja se já tem o python instalado (no bash): </p>
<pre>$ python --version</pre>
<h4>Instalar o Lmstudio</h4>
<a href="https://lmstudio.ai/">Dowload oficial</a>
<h3 id="config" >instalar a REST API do Lmstudio: </h3>
<pre>$ pip install lmstudio</pre>
<h4>Instalar Flask</h4>
<pre>$ pip install flask</pre>
<p>Para iniciar uma aplicação: </p>
<pre>$ flask --app sistema.py run </pre>

# 📝 Diagrama 📝
<a id="diagrama">Diagrama de caso de uso (UML) </a>
<img src="https://raw.githubusercontent.com/LeticiaHartstein/IA-MiddlewarePrompt-python-lmstudio-flask/3de7be0fc3f3085c94de496e00489dfc53aec9a3/Diagramas/Caso_de_uso-IA.svg" >

# 💾 Código 💾
<a id="codigo"></a>
<h3>Python</h3>
<a href="https://github.com/LeticiaHartstein/IA-MiddlewarePrompt-python-lmstudio-flask/blob/main/sistema.py" >📁Sistema.py📁</a>

```python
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
```
<h3>Html</h3>
<a href="https://github.com/LeticiaHartstein/IA-MiddlewarePrompt-python-lmstudio-flask/blob/main/templates/formBasico.html" >📁templates/formBasico.html📁</a>

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="{{ url_for('static', filename ='../static/estilo.css')}}">
    <title>Ia chat...</title>
</head>
<body>

    <!--Form para enviar as perguntas, usando metodo post-->
    <div class="redondo">
    <form method="POST">
        <h1>Resulos de IA</h1><br>
        <h4>Flask - Python - Lmstudio</h4>
        <hr>
        <input type="text" id="pergunta" name="pergunta" required>
        <input type="submit" value="Enviar">
    </form>
    </div>

    <div class="redondo">

        <h2>Prompts Q & A</h2> 
        <hr>
        <!--for loop para exibir as perguntas e respostas armazenadas na lista-->
        <!--como a lista já une os pares de perguntas e respostas, não é necessario demais procedimentos-->
        {%for pergunta, resposta in pergunta_e_resposta|reverse %}
            <div id="msg">
                <h3>Pergunta</h3>
                <p>{{pergunta}}</p>
                <h3>Resposta</h3>
                <p>{{resposta}}</p>
            </div>
        {%endfor%}
    </div>
    <!--Recebe os valores na váriavel doc e lê linha por linha-->
    <div class="redondo">
        <h1>Documento .txt de relatório:</h1>
        <hr>
        <div id="msg">
            {%for linha in doc%}
                {{linha}}
            {%endfor%}
        </div>
    </div>
</body>
</html>
```
<h3>Css</h3>
<a href="https://github.com/LeticiaHartstein/IA-MiddlewarePrompt-python-lmstudio-flask/blob/main/static/estilo.css" >📁static/estilo.css📁</a>

```css
body
{
    margin: 10vh;
    justify-self: center;
    display: flex;
    flex-direction: column;
    background-color: #2C3233;
    color: #07CFE0 ;
    font-family:system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
}
.redondo
{
    border: solid #24AAB6 2px ;
    padding: 2vw;
    align-items: center;
    background-color: #2C3E40;
    border-radius: 1vh;
    margin-bottom: 2vh;
}
.redondo input[type = text] 
{
    border-radius: 10px;
    padding: 1vh 10vw;
}
.redondo input[type = submit]{
    padding: 1vh 10vh;
    border: solid #07CFE0 2px;
    background-color: #1e87f0;
;
    border-radius: 10px;
}
.redondo input[type = submit]:hover
{
    border-color: #d7fcff;
    background-color: #1a8af9;
    box-shadow : -1px 2px #1f092885 ;
}
.redondo input[type = text] 
{
    box-shadow : -1px 2px #1f092885 ;

}
.redondo #msg
{
    border:solid #1e87f0 1px;
    padding: 10px;
    background-color:#2C3233 ;
    color:#d7fcff;
}
```
