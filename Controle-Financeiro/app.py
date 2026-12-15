from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

movimentacoes = []


@app.route("/")
def inicio():
    total = 0
    entradas = 0
    saidas = 0

    for item in movimentacoes:
        if item["tipo"] == "entrada":
            total += item["valor"]
            entradas += item["valor"]
        elif item["tipo"] == "saida":
            total -= item["valor"]
            saidas += item["valor"]
    

    return render_template(
        "index.html",
        movimentacoes=movimentacoes,
        total=total,
        saidas=saidas,
        entradas=entradas
    )


@app.route("/adicionar", methods=["POST"])
def adicionar():
    descricao = request.form["descricao"]
    valor = float(request.form["valor"])
    tipo = request.form["tipo"]

    movimentacoes.append({
        "descricao": descricao,
        "valor": valor,
        "tipo": tipo
    })

    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)
