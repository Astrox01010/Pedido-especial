from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang='pt-br'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>Pedido Especial</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #a54bff, #d6b3ff);
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            color: #333;
            text-align: center;
        }
        .card {
            background: white;
            padding: 24px;
            border-radius: 20px;
            width: 90%;
            max-width: 420px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
            animation: fadeIn 1s ease;
        }
        @keyframes fadeIn {
            0% { opacity: 0; transform: translateY(20px); }
            100% { opacity: 1; transform: translateY(0); }
        }
        @keyframes shake {
            0% { transform: translateX(0); }
            25% { transform: translateX(-6px); }
            50% { transform: translateX(6px); }
            75% { transform: translateX(-6px); }
            100% { transform: translateX(0); }
        }
        @keyframes pop {
            0% { transform: scale(0.8); opacity: 0; }
            100% { transform: scale(1); opacity: 1; }
        }
        .correct { animation: pop 0.5s ease forwards; color:#7e3bff; font-weight:bold; }
        .wrong { animation: shake 0.4s ease; color: red; }
        .hint {
            display: none;
            margin-top: 15px;
            background: #f2d9ff;
            padding: 12px;
            border-radius: 12px;
            font-weight: bold;
        }
        button {
            margin-top: 20px;
            padding: 12px 20px;
            border: none;
            background: #7e3bff;
            color: white;
            font-size: 16px;
            border-radius: 10px;
            cursor: pointer;
        }
        button:hover { background: #6b2dd1; }
        input {
            padding: 12px;
            width: 90%;
            border: 1px solid #aaa;
            border-radius: 10px;
            margin-top: 12px;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Rafaela Sampaio...</h2>
        <p>Alguém tem algo muito importante pra te perguntar.</p>

        <button onclick="showHint()">Mostrar dica</button>
        <div class='hint' id='hintBox'></div>

        <button onclick="showInput()">Descobrir quem é</button>

        <div id='final' style='display:none; font-size:20px; margin-top:20px;'>
            <p><strong>Quem é essa pessoa misteriosa?</strong></p>
            <input id='guess' type='text' placeholder='Digite o nome aqui'>
            <button onclick="checkName()">Confirmar</button>
            <p id='result' style='margin-top:15px; font-size:18px; display:none;'></p>
        </div>
    </div>

    <script>
        const hints = [
            'Essa pessoa gosta do Flamengo... 🔴⚫',
            'Usa uma pulseira e um relógio Casio 👀',
            'Ama conversar com você nas madrugadas ✨',
            'É anti-amor... mas com você foi mole 💘',
            'Gosta de trap e é um pouco preguiçoso 😴'
        ];

        let index = 0;

        function showHint(){
            const box = document.getElementById('hintBox');
            if(index < hints.length){
                box.style.display = 'block';
                box.innerHTML = hints[index];
                index++;
            } else {
                box.innerHTML = 'Acabaram as dicas! Acho que você já sabe... 😳';
            }
        }

        function showInput(){
            document.getElementById('final').style.display = 'block';
        }

        function checkName(){
            const inputElement = document.getElementById('guess');
            const input = inputElement.value.trim().toLowerCase();
            const result = document.getElementById('result');

            if(input === 'bernardo'){
                result.style.display = 'block';
                result.className = 'correct';
                result.innerHTML = 'Isso mesmo... sou eu, Bernardo 💜<br><br><strong>Rafaela, você aceita ir ao baile de formatura comigo?</strong>';
            } else {
                result.style.display = 'block';
                result.className = 'wrong';
                result.innerHTML = 'Nome incorreto! ❌';
                inputElement.value = '';
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)